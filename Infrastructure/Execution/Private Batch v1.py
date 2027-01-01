"""Run from a clean pinned Personal-Tools checkout with python -I -B.
Read a jobs object on stdin. The sole argument is a new private output directory."""
import hashlib,json,sys,tempfile,os
from pathlib import Path
if not sys.flags.isolated or not sys.dont_write_bytecode:
    raise SystemExit("Use python -I -B")
import runpy
request=json.load(sys.stdin)
if set(request)!={"jobs"}:
    raise ValueError("Expected jobs")
origin=Path.cwd()
out=Path(sys.argv[1]).resolve()
if origin==out or origin in out.parents:
    raise ValueError("Keep private output outside the checkout")
out.mkdir(mode=0o700)
os.chdir(out)
if set(request)=={"jobs"}:
    jobs=request["jobs"]
    if type(jobs)!=list or not 1<=len(jobs)<=100 or len(json.dumps(jobs))>65536:
        raise ValueError("Invalid batch")
    pins={
        "Tools/consolidate.py":"11095896fc39aeb321092227763174d0fed1efd255a68e1cca2bed3794025c16",
        "Tools/goal.py":"159398ddf2cd9b13eda196744a845a725a5e9325b4f363dca39515cd0dd3c633",
        "Tools/knowledge_web_explorer.py":"dce46c3fa4171cf5a3a384a8ad0cfddc7d354b15ec080430bf1f3b77988bf031",
        "Tools/multiobject.py":"f131dd756b339887320662fa19a28de3083fb3ccbfdac1fe06fc83969ee74200",
        "Tools/name.py":"cfc661f9b9200ed05cb74d4f6000b349186cb777bb217cb36c689d93c2741305",
        "Tools/observe.py":"9deefe833980dcbb2051cb545eea09b3baf933bed70de9a507b29927b1a229de",
        "Tools/pd.py":"84e42b07d1e1ad44f738e3ed6305d083da3e18113122a829eed64a096dce29f6",
        "Tools/plan.py":"6c7dda73ebce1d49df02f2e3eb795dece29f9362b87b0ad8b5e655870a4a7b06",
        "Tools/reconcile.py":"4e03f8a5015ccd483b621979318ac0a46fe18867730548621f2d726814c36b5b",
        "Tools/requirements.py":"32186eb1a22685612774f58b1fcbf860b497d37a99c5fb045f757265778ec222",
        "Tools/root_cause.py":"6d8c352127d9b633ca148e8a68c16cad587f6be6c696754bded9fb3e757cbc85",
        "Tools/search.py":"8fccac38701589a72f3d953dfbba6862c49570edbe9bf80e925b9eea230c7014",
        "Tools/show_me_the_math.py":"8072faf145a87be52a594f1d61b576829494209017a70e691b7a122a977f8760",
        "Tools/solve.py":"d4a62d33ee98ca698c7b1d72a97fcef2a490a939321e9704e453a7565106a79c",
        "Tools/verify.py":"15f8820f858cad7902da08b7cc95b5c2d8648ecfa7a0223ff4caf6de8a345e35",
        "Core/core.py": "c394276510ce155f258d1d707b13b847c3f9db1098a87621bb54b1c82d0b222c",
        "Core/performance.py": "39c293df345ab9a3c1649a9c0f7fbfc0dd7032a244586e64f14c7c08616eaab7",
        "Core/collaboration.py": "e4d48538c74a2dd8d1c3489d9e1fe5db1d97e3d3108d2861242c6aa65f114fae",
        "Tools/architect.py": "4572b54ad39682b6fa04c9cf47bf31f2045c09c7009966f673dacc4ab0e3a3f4",
        "Tools/currentness.py": "687a33f660a6b1ef994d879edbf53a653366596e1f32ab234a0e949a66cfd7d1",
        "Tools/integrity.py": "425f8fd60c6e14758cedced38c092e9d71e036d4311fc82ec6ccb8f2227db894",
        "Tools/pedagogy.py": "733a069c54400de119ccc58725725bd9d3c181ca2291dac73048ca4700688d58",
        "Tools/project_manager.py": "5de55405b02a76bb6922d76007e8cfbc949735dc96fb8d9579ae86bd0f11ce90",
        "Tools/prose.py": "153d1f46cfbd3d8d1950395d5e1cc85e8564a469892cc74d757d2c5726d50802",
        "Tools/question.py": "22670053d50508a70ebac49cc68e7e1073e5aa6b19849574b9abbd8779250ab1",
        "Tools/raise_the_ceiling.py": "bc99682a763b6994a3bfa10d2d5f5ce4270f8c585d6f598288aca732642faf19",
        "Tools/repair.py": "ff77ff320f6648fe97d2cc7856c3f8cf970e68156604beca33b4783d36a47643",
        "Tools/transfer.py": "e1f18b5225418ccf281b1ae745c8e5d0cba09bc8b6cf27ade3c6e71986324567",
        "Batch Execution v1.1.py": "8038cf3318594fab1bbc4f998523dec2151639072b0f2fca4a8b323a0551b677"
    }
    with tempfile.TemporaryDirectory() as tmp:
        for name,digest in pins.items():
            data=(origin / ("Infrastructure/Execution" if name == "Batch Execution v1.1.py" else "Reasoning") / name).read_bytes()
            if hashlib.sha256(data).hexdigest()!=digest:
                raise ValueError("Runtime changed: "+name)
            dest=Path(tmp)/name
            dest.parent.mkdir(exist_ok=True)
            dest.write_bytes(data)
        sys.path.append(tmp)
        adapter=runpy.run_path(str(Path(tmp)/"Batch Execution v1.1.py"))
        from Core.collaboration import CollaborationSession, Application
        from Tools import architect, currentness, integrity, pedagogy, project_manager, prose, question, raise_the_ceiling, repair, transfer
        from Tools import consolidate, goal, knowledge_web_explorer, multiobject, name, observe, pd, plan, reconcile, requirements, root_cause, search, show_me_the_math, solve, verify
        def solve_cases(required,protected,candidates,receipts=()):
            def convert(cls,row,keys):
                fields=dict(row)
                for k in keys:
                    if type(fields[k])!=list:
                        raise ValueError("Expected list")
                    fields[k]=frozenset(fields[k])
                return cls(**fields)
            return solve.solve(required,protected,[convert(solve.Candidate,r,("effects","preserves")) for r in candidates],
                [convert(solve.Receipt,r,("effects","preserves","violations")) for r in receipts])
        operations={
            "consolidate.units":lambda units,edges=():consolidate.run_consolidate([consolidate.Unit(**dict(u,provenance=tuple(u["provenance"]),qualifications=tuple(u.get("qualifications",())))) for u in units],[consolidate.Edge(**e) for e in edges]),
            "goal.coverage":goal.audit_parent_coverage,
            "knowledge_web_explorer.audit":knowledge_web_explorer.audit,
            "multiobject.hierarchy":lambda domains,allowed:multiobject.analyze_projection_hierarchy(domains,allowed),
            "name.select":lambda candidates,**kw:name.select_name([name.NameCandidate(**c) for c in candidates],**kw),
            "observe.sample":lambda candidates,limit:observe.select_coverage_sample(candidates,limit),
            "pd.partition":lambda cases:pd.result_partition(cases,rho=lambda x:x,approx=lambda a,b:a==b),
            "plan.readiness":lambda packages,**kw:plan.review_work_readiness([plan.WorkPackage(**p) for p in packages],**kw),
            "reconcile.assertions":lambda expected,prior,incoming:reconcile.reconcile(expected,[reconcile.Assertion(**a) for a in prior],[reconcile.Assertion(**a) for a in incoming]),
            "requirements.recover":lambda expected,evidence:requirements.recover(expected,[requirements.Evidence(**e) for e in evidence]),
            "root_cause.recurrence":root_cause.audit_recurrence,
            "search.corpus":lambda query,expected_ids,documents:search.search(query,expected_ids,[search.Document(**d) for d in documents]),
            "show_me_the_math.closure":show_me_the_math.load_bearing_closure,
            "solve.candidates":solve_cases,
            "verify.witnesses":lambda basis,required,witnesses:verify.verify(basis,required,[verify.Witness(**w) for w in witnesses]),
            "architect.cycles":architect.cyclic_components,
            "currentness.assess":lambda built,latest,**kw:currentness.assess(currentness.Basis(**built),currentness.Basis(**latest),**kw),
            "integrity.reopen":lambda **kw:sorted(integrity.reopen_set(**kw)),
            "pedagogy.hues":pedagogy.regular_hues,
            "pedagogy.contrast":pedagogy.contrast_ratio,
            "project_manager.frontier":lambda work:project_manager.frontier([project_manager.Work(**x) for x in work]),
            "prose.assess":prose.assess,
            "prose.voice":prose.voice_diagnostics,
            "question.decision":question.decision_footprint,
            "raise_the_ceiling.dominates":raise_the_ceiling.strict_dominates,
            "raise_the_ceiling.compare":raise_the_ceiling.run_raise_the_ceiling,
            "repair.patch":lambda original,edits:repair.make_text_patch(original,[repair.TextEdit(**x) for x in edits]),
            "transfer.assess":lambda proposal:transfer.assess(transfer.Proposal(**proposal))}
        def bind(name,fn):
            return Application(name,name.split('.')[0],pins["Tools/"+name.split(".")[0]+".py"],"Public scoped check",lambda session,**kw:fn(**kw))
        session=CollaborationSession([bind(k,v) for k,v in operations.items()])
        basis=hashlib.sha256(adapter["encode"](jobs).encode()).hexdigest()
        report=adapter["execute"](session,jobs,basis=basis,packet=Path.cwd()/"Receipts v1.json")
        report.update(basis=basis,families=len({r.tool_id for r in session.receipts()}))
        packet=json.loads(Path("Receipts v1.json").read_text())["packet"]
        report["preview"]=[[r["call_id"],adapter["encode"](r["result"])[:120]] for r in packet["receipts"] if not isinstance(r["result"],dict) or "status" not in r["result"]][:6]
        summary=adapter["encode"](report)
        Path("Report v1.json").write_text(summary)
        print(summary)
        sys.exit(1 if report["skipped"] or report["errors_or_open"] else 0)
