# Phone page template

Write `<name>-phone.html` as an exact copy of the template below, with one change: replace the line `__CARDS_JSON__` with the full cards JSON (the same object you saved in `<name>-cards.json`).

Rules for the JSON you paste in:

- It must be valid JSON on its own (double quotes, no trailing commas).
- Replace every `</` inside it with `<\/`, and every `<!--` with `<\!--`, so the page's data block cannot end early.
- Change nothing else in the template. The page builds the lesson, cards and quiz from the JSON and escapes all text, so do not add HTML to the JSON.

After writing the file, read it back and check that the JSON between the `<script id="data" ...>` tags is complete.

```html
<!DOCTYPE html>
<html lang="en-GB"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Lesson</title>
<style>
:root{--bg:#fafaf7;--ink:#1c1c1a;--mute:#6b6b66;--line:#deddd6;--accent:#1f5f8b;--ok:#2f7a3d;--bad:#a83232}
@media (prefers-color-scheme:dark){:root{--bg:#151514;--ink:#ecebe6;--mute:#9c9b95;--line:#33332f;--accent:#7fb3d9;--ok:#7cc48a;--bad:#e08a8a}}
*{box-sizing:border-box}body{margin:0;font:17px/1.55 -apple-system,system-ui,"Segoe UI",Roboto,sans-serif;background:var(--bg);color:var(--ink)}
header{position:sticky;top:0;background:var(--bg);border-bottom:1px solid var(--line);padding:10px 16px;z-index:2}
header h1{font-size:17px;margin:0 0 8px}nav{display:flex;gap:6px}
nav button{flex:1;padding:9px 4px;border:1px solid var(--line);background:transparent;color:var(--ink);border-radius:8px;font:inherit;font-size:15px}
nav button[aria-selected=true]{background:var(--accent);border-color:var(--accent);color:#fff}
main{max-width:640px;margin:0 auto;padding:16px 18px 60px}section[hidden]{display:none}
h2{font-size:22px;line-height:1.25}h3{font-size:18px;margin-top:1.6em}
.card{border:1px solid var(--line);border-radius:14px;min-height:220px;padding:22px;display:flex;align-items:center;justify-content:center;text-align:center;font-size:19px;cursor:pointer;user-select:none}
.card.back{background:color-mix(in srgb,var(--accent) 10%,transparent)}
.row{display:flex;justify-content:space-between;align-items:center;margin-top:12px;color:var(--mute);font-size:15px}
.row button,.opt{font:inherit;border:1px solid var(--line);background:transparent;color:var(--ink);border-radius:10px;padding:10px 14px}
.opt{display:block;width:100%;text-align:left;margin:8px 0}.opt.ok{border-color:var(--ok);color:var(--ok)}.opt.bad{border-color:var(--bad);color:var(--bad)}
.exp{color:var(--mute);font-size:15px}footer{color:var(--mute);font-size:13px;text-align:center;margin-top:30px}
</style></head><body>
<header><h1 id="title"></h1><nav role="tablist">
<button role="tab" aria-selected="true" data-t="lesson">Lesson</button>
<button role="tab" aria-selected="false" data-t="cards">Cards</button>
<button role="tab" aria-selected="false" data-t="quiz">Quiz</button></nav></header>
<main>
<section id="lesson"></section>
<section id="cards" hidden><div id="card" class="card" role="button" tabindex="0"></div>
<div class="row"><button id="prev">Back</button><span id="count"></span><button id="next">Next</button></div>
<p class="exp">Tap the card to turn it over.</p></section>
<section id="quiz" hidden><div id="qbox"></div><p id="score" class="exp"></p></section>
<footer id="foot"></footer>
</main>
<script id="data" type="application/json">
__CARDS_JSON__
</script>
<script>
const DATA=JSON.parse(document.getElementById('data').textContent);
const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');
const inl=s=>esc(s).replace(/\*\*(.+?)\*\*/g,'<strong>$1</strong>');
function md(src){const out=[];let ul=false;
 String(src).split(/\r?\n/).forEach(raw=>{const l=raw.replace(/\s+$/,'');const h=l.match(/^(#{1,3})\s+(.*)$/);const b=l.match(/^\s*[-*]\s+(.*)$/);
  if(b){if(!ul){out.push('<ul>');ul=true}out.push('<li>'+inl(b[1])+'</li>');return}
  if(ul){out.push('</ul>');ul=false}
  if(h){const n=Math.min(h[1].length+1,4);out.push('<h'+n+'>'+inl(h[2])+'</h'+n+'>')}else if(l.trim())out.push('<p>'+inl(l)+'</p>')});
 if(ul)out.push('</ul>');return out.join('\n')}
document.title=DATA.title;document.getElementById('title').textContent=DATA.title;
document.getElementById('foot').textContent='Made from '+(DATA.source||'the source document')+'. Check anything important against the original.';
document.getElementById('lesson').innerHTML=md(DATA.lesson_markdown);
document.querySelectorAll('nav button').forEach(b=>b.onclick=()=>{
 document.querySelectorAll('nav button').forEach(x=>x.setAttribute('aria-selected',x===b));
 document.querySelectorAll('main section').forEach(s=>s.hidden=s.id!==b.dataset.t);window.scrollTo(0,0)});
let i=0,flip=false;const card=document.getElementById('card');
function show(){const c=DATA.flashcards[i];card.textContent=flip?c.back:c.front;card.classList.toggle('back',flip);
 document.getElementById('count').textContent=(i+1)+' of '+DATA.flashcards.length}
card.onclick=()=>{flip=!flip;show()};card.onkeydown=e=>{if(e.key===' '||e.key==='Enter'){e.preventDefault();card.onclick()}};
document.getElementById('next').onclick=()=>{i=(i+1)%DATA.flashcards.length;flip=false;show()};
document.getElementById('prev').onclick=()=>{i=(i-1+DATA.flashcards.length)%DATA.flashcards.length;flip=false;show()};
show();
let right=0,done=0;const qbox=document.getElementById('qbox');
DATA.quiz.forEach((q,n)=>{const d=document.createElement('div');const h=document.createElement('h3');h.textContent=(n+1)+'. '+q.question;d.appendChild(h);
 const e=document.createElement('p');e.className='exp';
 q.options.forEach((o,k)=>{const b=document.createElement('button');b.className='opt';b.textContent=o;b.onclick=()=>{
  if(d.dataset.done)return;d.dataset.done=1;done++;if(k===q.answer)right++;
  d.querySelectorAll('.opt').forEach((x,j)=>{if(j===q.answer)x.classList.add('ok');else if(j===k)x.classList.add('bad')});
  e.textContent=(k===q.answer?'Correct. ':'Not quite. ')+(q.explanation||'');
  document.getElementById('score').textContent='Score: '+right+' of '+done+(done===DATA.quiz.length?' (finished)':'')};d.appendChild(b)});
 d.appendChild(e);qbox.appendChild(d)});
</script></body></html>
```
