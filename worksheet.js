'use strict';
const bank=window.QUESTION_BANK;
const names={2:'द्वितीया',6:'षष्ठी',7:'सप्तमी'};
const concepts={object:'कर्मपदम्',destination:'गमनम्',upapada:'उपपदम्',double:'द्विकर्मकः',nonfinite:'क्त्वा, ल्यप्, तुमुन् — कर्मपदम्',relation:'सम्बन्धः',position:'पुरतः, पृष्ठतः इत्यादि',location:'स्थानम्',time:'कालः'};
const by=id=>document.getElementById(id);
const escapeText=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const shuf=arr=>{const a=[...arr];for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]];}return a;};
const selected=()=>[...document.querySelectorAll('input[name=cases]:checked')].map(e=>Number(e.value));
let current=[], currentTitle='', currentCases=[], previous=[], setCode='';
function sourcePool(){let cs=selected();return bank.filter(q=>q.stem_class!=='verb'&&['sg','pl'].includes(q.number)&&cs.includes(q.vibhakti)&&(cs.length===1||q.mixed_ok!==false));}
function pool(){const uniq=new Set();return sourcePool().filter(q=>{
 if(by('concept').value!=='all'&&q.relation!==by('concept').value)return false;
 if(by('level').value==='basic'&&!['a','aa','ii'].includes(q.stem_class))return false;
 if(by('number').value!=='all'&&q.number!==by('number').value)return false;
 if(by('gender').value!=='all'&&q.gender!==by('gender').value)return false;
 if(by('difficulty').value!=='all'&&q.base_difficulty!==Number(by('difficulty').value))return false;
 const key=q.template+'|'+q.lemma_display;if(uniq.has(key))return false;uniq.add(key);return true;
});}
function refresh(){const old=by('concept').value;const rel=[...new Set(sourcePool().map(q=>q.relation))];by('concept').replaceChildren(new Option('सर्वे','all'),...rel.map(x=>new Option(concepts[x]||x,x)));if(rel.includes(old))by('concept').value=old;const p=pool(),n=Number(by('count').value);by('available').textContent=`${p.length} प्रश्नाः सन्ति।`+(p.length<n?' · '+`Only ${p.length} available; broaden the filters for ${n}.`:'');by('generate').disabled=p.length===0;}
function sample(p,n){ // balance cases and number, then prefer varied gender and stems
 const old=new Set(previous); const groups=new Map();for(const q of shuf(p)){const k=`${q.vibhakti}:${q.number}`;if(!groups.has(k))groups.set(k,[]);groups.get(k).push(q);}const rows=[],counts={};
 while(rows.length<n&&[...groups.values()].some(g=>g.length)){for(const g of shuf([...groups.values()])){if(!g.length||rows.length>=n)continue;g.sort((a,b)=>(counts[a.gender+':'+a.stem_class]||0)-(counts[b.gender+':'+b.stem_class]||0)||Number(old.has(a.id))-Number(old.has(b.id)));const q=g.shift();rows.push(q);const k=q.gender+':'+q.stem_class;counts[k]=(counts[k]||0)+1;}}
 return shuf(rows);
}
function heading(title,answers=false){return `<div class="printed-title"><div class="print-brand">विभक्ति-अभ्यासः <span class="set-code">${escapeText(setCode)}</span></div><h2>${escapeText(title)}${answers?' · उत्तराणि':''}</h2><p>${answers?'': 'उचितं रूपं रिक्तस्थाने लिखतु।'}</p>${answers?'':'<div class="student-line"><span>नाम __________________________</span><span>दिनाङ्कः ______________</span></div>'}</div>`;}
function questionHtml(q,i){const [before,after]=q.template.split('@');return `<div class="paper-question"><span class="paper-no">${i+1}.</span><span>${escapeText(before)}<span class="write-space" aria-label="blank"></span> <span class="given-word">(${escapeText(q.lemma_display)})</span>${escapeText(after)}</span></div>`;}
function keyHtml(){return `<section class="answer-sheet">${heading(currentTitle,true)}<div class="paper-key">${current.map((q,i)=>`<div><span class="paper-no">${i+1}.</span> <strong>${escapeText(q.accepted_answers.join(' / '))}</strong>${currentCases.length>1?` <small>(${names[q.vibhakti]})</small>`:''}</div>`).join('')}</div></section>`;}
function render(){const sheets=[];for(let i=0;i<current.length;i+=25){sheets.push(`<section class="question-sheet">${heading(currentTitle)}<div class="paper-questions">${current.slice(i,i+25).map((q,j)=>questionHtml(q,i+j)).join('')}</div><div class="paper-bottom">${i+1}–${Math.min(i+25,current.length)} / ${current.length}</div></section>`);}by('printArea').innerHTML=sheets.join('')+keyHtml();by('keyPreview').innerHTML=keyHtml();by('keyDetails').hidden=false;by('keyDetails').open=false;['printQuestions','printAnswers','printBoth'].forEach(id=>by(id).disabled=false);by('setStatus').textContent=`${current.length} प्रश्नाः · ${currentCases.map(c=>names[c]).join(' · ')}`;}
function generate(){const p=pool(),n=Number(by('count').value);if(!p.length)return;currentCases=selected();currentTitle=currentCases.length===1?names[currentCases[0]]+' विभक्तिः':'मिश्राभ्यासः';current=sample(p,Math.min(n,p.length));previous=current.map(q=>q.id);let hash=2166136261;for(const ch of previous.join('|'))hash=Math.imul(hash^ch.charCodeAt(0),16777619);setCode=(hash>>>0).toString(36).toUpperCase().padStart(7,'0');render();}
function print(mode){if(!current.length)return;document.body.dataset.print=mode;const paper=by('size').value==='a4'?'A4':'letter';by('pageStyle').textContent=`@page {size:${paper}; margin:12mm 15mm;}`;window.print();}
window.addEventListener('afterprint',()=>delete document.body.dataset.print);
by('sheetForm').addEventListener('change',e=>{refresh();if(current.length&&e.target.id!=='size')by('setStatus').textContent='पूर्वं चिताः प्रश्नाः। · Settings changed. Generate again for the new filters.';});
by('sheetForm').addEventListener('submit',e=>{e.preventDefault();generate();});
by('printQuestions').onclick=()=>print('questions');by('printAnswers').onclick=()=>print('answers');by('printBoth').onclick=()=>print('both');
const requested=new URLSearchParams(location.search).get('case');if(requested==='mix'||['2','6','7'].includes(requested)){document.querySelectorAll('input[name=cases]').forEach(b=>b.checked=requested==='mix'||b.value===requested);}
refresh();generate();
