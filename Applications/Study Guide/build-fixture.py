"""Build an isolated offline synthetic fixture from the moved application modules."""
import json
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parent
paths = json.loads((ROOT / "modules.json").read_text(encoding="utf-8"))
def script(name):
    body = (ROOT / name).read_text(encoding="utf-8")
    if "</script" in body.lower():
        raise ValueError("Unsafe inline script boundary: " + name)
    return "<script>" + body + "</script>"
html = """<!doctype html><html lang="en"><meta charset="utf-8"><title>Study Guide source fixture</title>
<style>body{font:1rem system-ui;max-width:38rem;margin:3rem auto;padding:1rem;color:#182032}fieldset{border:1px solid #b6bcc8;padding:1rem}label{display:block;margin:1rem 0}button{padding:.6rem 1rem}#result{margin-top:1rem}</style>
<h1>Study Guide source fixture</h1><p>Original synthetic question. No production data or learner storage.</p>
<fieldset><legend id="question"></legend><div id="options"></div><button id="submit">Check answer</button></fieldset><output id="result" aria-live="polite"></output>
"""
html += script("fixture.js") + "".join(script(p) for p in paths)
html += """<script>
fixtureSetup();document.getElementById('question').textContent=fixtureQuestion.prompt;
for(const [i,o] of fixtureQuestion.options.entries()){const label=document.createElement('label'),r=document.createElement('input');r.type='radio';r.name='answer';r.value=i;label.append(r,' '+o.text);document.getElementById('options').append(label);}
document.getElementById('submit').onclick=()=>{const chosen=document.querySelector('input[name=answer]:checked');if(!chosen)return;const a={committed:true,selected:[Number(chosen.value)]};const score=PB.scoring.scoreItem(fixtureQuestion,a);document.getElementById('result').textContent=PB.scoring.scoreText(score)+' — '+fixtureQuestion.options[Number(chosen.value)].reason;};
</script></html>"""
target=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/"fixture.html"
target.write_bytes(html.encode("utf-8"))
print("Built",target)
