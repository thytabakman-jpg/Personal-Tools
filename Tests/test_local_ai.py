"""Transport and admission verification; no live model required."""
from contextlib import redirect_stdout
from io import StringIO
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from threading import Thread
import unittest
from unittest.mock import patch
from Tools.local_ai import LocalModel, consult, main


class LocalAITests(unittest.TestCase):
    def setUp(self):
        self.reply = {"model":"test-model","choices":[{"finish_reason":"stop",
            "message":{"content":json.dumps({"decision":"MATCH","explanation":"same name",
                                             "evidence_ids":["a"]})}}]}
        self.http_status = 200
        self.request = None
        self.raw = None
        owner = self
        class Handler(BaseHTTPRequestHandler):
            def do_POST(self):
                owner.request = (self.path,self.headers.get("Authorization"),
                                 json.loads(self.rfile.read(int(self.headers["Content-Length"]))))
                self.send_response(owner.http_status)
                self.end_headers()
                self.wfile.write(owner.raw if owner.raw is not None else json.dumps(owner.reply).encode())
            def log_message(self,*args):
                pass
        self.server = HTTPServer(("127.0.0.1",0),Handler)
        self.worker = Thread(target=self.server.serve_forever,daemon=True)
        self.worker.start()
        self.model = LocalModel(self.server.server_port,"test-model","test-key")
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.worker.join)
        self.addCleanup(self.server.shutdown)

    def run_task(self):
        return consult(self.model,"classify",{"a":"untrusted evidence"},["MATCH","DISTINCT"],timeout=2)

    def test_proposal_and_explicit_loopback_protocol(self):
        result=self.run_task()
        self.assertEqual(result["status"],"PROPOSED")
        self.assertEqual(result["verification"],"UNVERIFIED_MODEL_OUTPUT")
        self.assertEqual(self.request[:2],("/v1/chat/completions","Bearer test-key"))
        self.assertFalse(self.request[2]["stream"])

    def test_unadmitted_evidence(self):
        self.reply["choices"][0]["message"]["content"]=json.dumps(
            {"decision":"MATCH","explanation":"x","evidence_ids":["invented"]})
        self.assertEqual(self.run_task()["status"],"OPEN")

    def test_unknown_choice_and_empty_evidence(self):
        for decision,ids in [("EXECUTE",["a"]),("MATCH",[])]:
            self.reply["choices"][0]["message"]["content"]=json.dumps(
                {"decision":decision,"explanation":"x","evidence_ids":ids})
            self.assertEqual(self.run_task()["status"],"OPEN")

    def test_model_mismatch_and_truncation(self):
        self.reply["model"]="different"
        self.assertEqual(self.run_task()["status"],"OPEN")
        self.reply["model"]="test-model"
        self.reply["choices"][0]["finish_reason"]="length"
        self.assertEqual(self.run_task()["status"],"OPEN")

    def test_duplicate_json_and_http_failure(self):
        self.raw=b'{"model":"test-model","model":"other"}'
        self.assertEqual(self.run_task()["status"],"OPEN")
        self.http_status=302
        self.assertEqual(self.run_task()["reason"],"HTTP_302")

    def test_bad_inputs(self):
        for choices in [[], "MATCH", ["OPEN"], ["MATCH","MATCH"]]:
            with self.assertRaises(ValueError):
                consult(self.model,"classify",{"a":"x"},choices)
        with self.assertRaises(ValueError):
            consult(self.model,"classify",{"a":"x"*100},["MATCH"],max_input_bytes=2)
        self.assertIsNone(self.request)

    def test_open_and_stable_basis(self):
        self.reply["choices"][0]["message"]["content"]=json.dumps(
            {"decision":"OPEN","explanation":"insufficient","evidence_ids":[]})
        a=self.run_task();b=self.run_task()
        self.assertEqual(a["status"],"OPEN")
        self.assertEqual(a["basis_sha256"],b["basis_sha256"])

    def test_oversize_response(self):
        self.raw=b"x"*262145
        self.assertEqual(self.run_task()["reason"],"RESPONSE_TOO_LARGE")


    def test_invalid_utf8_and_credentials(self):
        for model, task in [(LocalModel(self.model.port, "test-model", "bad key"), "x"),
                            (LocalModel(self.model.port, "test-model", "\x00"), "x"),
                            (self.model, "\ud800")]:
            with self.assertRaises(ValueError):
                consult(model, task, {"a": "x"}, ["MATCH"])
        self.assertIsNone(self.request)
        self.assertNotIn("test-key", repr(self.model))

    def test_invalid_unicode_response(self):
        self.reply["choices"][0]["message"]["content"] = json.dumps(
            {"decision": "MATCH", "explanation": "\ud800", "evidence_ids": ["a"]})
        self.assertEqual(self.run_task()["reason"], "INVALID_PROVIDER_RESPONSE")

    def test_request_identity_separates_generation_settings(self):
        a = self.run_task()
        b = consult(self.model, "classify", {"a": "untrusted evidence"},
                    ["MATCH", "DISTINCT"], timeout=2, max_tokens=32)
        self.assertEqual(a["basis_sha256"], b["basis_sha256"])
        self.assertNotEqual(a["request_sha256"], b["request_sha256"])
        self.assertEqual(len(a["request_sha256"]), 64)

    def test_smoke_cli_success_and_failure(self):
        args = ["--smoke-test", "--port", str(self.model.port), "--model", "test-model", "--timeout", "2"]
        for decision, ids, expected in [("MATCH", ["a", "b"], 0),
                                        ("DISTINCT", ["a", "b"], 1),
                                        ("MATCH", ["a"], 1), ("OPEN", [], 1)]:
            self.reply["choices"][0]["message"]["content"] = json.dumps(
                {"decision": decision, "explanation": "fixture", "evidence_ids": ids})
            out = StringIO()
            with patch.dict("os.environ", {"LOCAL_AI_API_KEY": "test-key"}), redirect_stdout(out):
                self.assertEqual(main(args), expected)
            report = json.loads(out.getvalue())
            self.assertEqual(report["smoke_passed"], expected == 0)
            self.assertNotIn("test-key", out.getvalue())
            self.assertEqual(self.request[1], "Bearer test-key")


if __name__=="__main__":
    unittest.main()
