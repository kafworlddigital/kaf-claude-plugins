#!/usr/bin/env python3
"""Build a single self-contained phone page (lesson, flashcards, quiz) from a cards JSON file.

Usage: build_cards.py <cards.json> <output.html>
No internet connection or external files are needed to open the result.
Part of the deck-to-phone-trainer plugin by KAF World Digital Ltd (MIT licence).
"""
import html
import json
import re
import sys


def fail(msg):
    sys.stderr.write("Problem with the cards file: " + msg + "\n")
    sys.exit(1)


def validate(d):
    for key in ("title", "lesson_markdown", "flashcards", "quiz"):
        if key not in d:
            fail(f'missing "{key}"')
    if not isinstance(d["flashcards"], list) or not d["flashcards"]:
        fail('"flashcards" must be a non-empty list')
    for i, c in enumerate(d["flashcards"], 1):
        if not str(c.get("front", "")).strip() or not str(c.get("back", "")).strip():
            fail(f"flashcard {i} needs both front and back")
    if not isinstance(d["quiz"], list) or not d["quiz"]:
        fail('"quiz" must be a non-empty list')
    for i, q in enumerate(d["quiz"], 1):
        opts = q.get("options")
        if not isinstance(opts, list) or len(opts) < 2:
            fail(f"quiz question {i} needs at least two options")
        a = q.get("answer")
        if not isinstance(a, int) or not 0 <= a < len(opts):
            fail(f"quiz question {i} has an answer index outside its options")


def md_to_html(md):
    """Small, safe Markdown subset: headings, bullets, bold, paragraphs."""
    out, in_list = [], False
    for raw in md.splitlines():
        line = raw.rstrip()
        esc = html.escape(line)
        esc = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", esc)
        m = re.match(r"^(#{1,3})\s+(.*)$", esc)
        b = re.match(r"^\s*[-*]\s+(.*)$", esc)
        if b:
            if not in_list:
                out.append("<ul>")
                in_list = True
            out.append(f"<li>{b.group(1)}</li>")
            continue
        if in_list:
            out.append("</ul>")
            in_list = False
        if m:
            level = min(len(m.group(1)) + 1, 4)
            out.append(f"<h{level}>{m.group(2)}</h{level}>")
        elif esc.strip():
            out.append(f"<p>{esc}</p>")
    if in_list:
        out.append("</ul>")
    return "\n".join(out)


PAGE = """<!DOCTYPE html>
<html lang="en-GB"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>
:root{{--bg:#fafaf7;--ink:#1c1c1a;--mute:#6b6b66;--line:#deddd6;--accent:#1f5f8b;--ok:#2f7a3d;--bad:#a83232}}
@media (prefers-color-scheme:dark){{:root{{--bg:#151514;--ink:#ecebe6;--mute:#9c9b95;--line:#33332f;--accent:#7fb3d9;--ok:#7cc48a;--bad:#e08a8a}}}}
*{{box-sizing:border-box}}body{{margin:0;font:17px/1.55 -apple-system,system-ui,"Segoe UI",Roboto,sans-serif;background:var(--bg);color:var(--ink)}}
header{{position:sticky;top:0;background:var(--bg);border-bottom:1px solid var(--line);padding:10px 16px;z-index:2}}
header h1{{font-size:17px;margin:0 0 8px}}nav{{display:flex;gap:6px}}
nav button{{flex:1;padding:9px 4px;border:1px solid var(--line);background:transparent;color:var(--ink);border-radius:8px;font:inherit;font-size:15px}}
nav button[aria-selected=true]{{background:var(--accent);border-color:var(--accent);color:#fff}}
main{{max-width:640px;margin:0 auto;padding:16px 18px 60px}}section[hidden]{{display:none}}
h2{{font-size:22px;line-height:1.25}}h3{{font-size:18px;margin-top:1.6em}}
.card{{border:1px solid var(--line);border-radius:14px;min-height:220px;padding:22px;display:flex;align-items:center;justify-content:center;text-align:center;font-size:19px;cursor:pointer;user-select:none}}
.card.back{{background:color-mix(in srgb,var(--accent) 10%,transparent)}}
.row{{display:flex;justify-content:space-between;align-items:center;margin-top:12px;color:var(--mute);font-size:15px}}
.row button,.opt{{font:inherit;border:1px solid var(--line);background:transparent;color:var(--ink);border-radius:10px;padding:10px 14px}}
.opt{{display:block;width:100%;text-align:left;margin:8px 0}}.opt.ok{{border-color:var(--ok);color:var(--ok)}}.opt.bad{{border-color:var(--bad);color:var(--bad)}}
.exp{{color:var(--mute);font-size:15px}}footer{{color:var(--mute);font-size:13px;text-align:center;margin-top:30px}}
</style></head><body>
<header><h1>{title}</h1><nav role="tablist">
<button role="tab" aria-selected="true" data-t="lesson">Lesson</button>
<button role="tab" aria-selected="false" data-t="cards">Cards</button>
<button role="tab" aria-selected="false" data-t="quiz">Quiz</button></nav></header>
<main>
<section id="lesson">{lesson}</section>
<section id="cards" hidden><div id="card" class="card" role="button" tabindex="0"></div>
<div class="row"><button id="prev">Back</button><span id="count"></span><button id="next">Next</button></div>
<p class="exp">Tap the card to turn it over.</p></section>
<section id="quiz" hidden><div id="qbox"></div><p id="score" class="exp"></p></section>
<footer>Made from {source}. Check anything important against the original.</footer>
</main>
<script>
const DATA={data};
document.querySelectorAll('nav button').forEach(b=>b.onclick=()=>{{
 document.querySelectorAll('nav button').forEach(x=>x.setAttribute('aria-selected',x===b));
 document.querySelectorAll('main section').forEach(s=>s.hidden=s.id!==b.dataset.t);window.scrollTo(0,0);}});
let i=0,flip=false;const card=document.getElementById('card');
function show(){{const c=DATA.flashcards[i];card.textContent=flip?c.back:c.front;card.classList.toggle('back',flip);
 document.getElementById('count').textContent=(i+1)+' of '+DATA.flashcards.length;}}
card.onclick=()=>{{flip=!flip;show();}};card.onkeydown=e=>{{if(e.key===' '||e.key==='Enter'){{e.preventDefault();card.onclick();}}}};
document.getElementById('next').onclick=()=>{{i=(i+1)%DATA.flashcards.length;flip=false;show();}};
document.getElementById('prev').onclick=()=>{{i=(i-1+DATA.flashcards.length)%DATA.flashcards.length;flip=false;show();}};
show();
let right=0,done=0;const qbox=document.getElementById('qbox');
DATA.quiz.forEach((q,n)=>{{const d=document.createElement('div');const h=document.createElement('h3');h.textContent=(n+1)+'. '+q.question;d.appendChild(h);
 const e=document.createElement('p');e.className='exp';
 q.options.forEach((o,k)=>{{const b=document.createElement('button');b.className='opt';b.textContent=o;b.onclick=()=>{{
  if(d.dataset.done)return;d.dataset.done=1;done++;if(k===q.answer)right++;
  d.querySelectorAll('.opt').forEach((x,j)=>{{if(j===q.answer)x.classList.add('ok');else if(j===k)x.classList.add('bad');}});
  e.textContent=(k===q.answer?'Correct. ':'Not quite. ')+(q.explanation||'');
  document.getElementById('score').textContent='Score: '+right+' of '+done+(done===DATA.quiz.length?' (finished)':'');}};d.appendChild(b);}});
 d.appendChild(e);qbox.appendChild(d);}});
</script></body></html>
"""


def main():
    if len(sys.argv) != 3:
        sys.stderr.write("Usage: build_cards.py <cards.json> <output.html>\n")
        sys.exit(2)
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            d = json.load(f)
    except json.JSONDecodeError as e:
        fail(f"not valid JSON ({e})")
    validate(d)
    data = json.dumps({"flashcards": d["flashcards"], "quiz": d["quiz"]}, ensure_ascii=False)
    data = data.replace("</", "<\\/")  # keep the script block intact
    page = PAGE.format(
        title=html.escape(d["title"]),
        source=html.escape(d.get("source", "the source document")),
        lesson=md_to_html(d["lesson_markdown"]),
        data=data,
    )
    with open(sys.argv[2], "w", encoding="utf-8") as f:
        f.write(page)
    print(f"Saved {sys.argv[2]}: {len(d['flashcards'])} flashcards, {len(d['quiz'])} quiz questions.")


if __name__ == "__main__":
    main()
