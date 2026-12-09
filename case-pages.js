'use strict';
const CASE_PATHS={'2':'dvitiya.html','6':'shashthi.html','7':'saptami.html','mix':'mixed.html'};
const CONCEPTS={object:'कर्मपदम्',destination:'गमनम्',upapada:'उपपदम्',double:'द्विकर्मकः',nonfinite:'क्त्वा, ल्यप्, तुमुन् — कर्मपदम्',relation:'सम्बन्धः',position:'पुरतः, पृष्ठतः इत्यादि',location:'स्थानम्',time:'कालः',ktva:'क्त्वान्तम्',lyap:'ल्यबन्तम्',tumun:'तुमुनन्तम्'};
const pageScope=document.body.dataset.scope||'';
function caseNavigation(){
 const nav=document.querySelector('.case-nav');
 if(!nav)return;
 const current=location.pathname.split('/').pop()||'index.html';
 nav.querySelectorAll('a').forEach(a=>{if(a.getAttribute('href')===current)a.setAttribute('aria-current','page');});
}
function caseLayout(){
 if(!pageScope)return;
 settings.module=pageScope;
 const intro=root.querySelector('.editorial-hero'), chapters=root.querySelector('.chapter-index');
 chapters.remove(); root.querySelector('.future').remove(); root.querySelector('.teacher-index').remove();
 const l=LESSONS.find(x=>x.id===pageScope);
 let title=l?l.title:'मिश्राभ्यासः';
 const selected=pageScope==='mix'?['द्वितीया','षष्ठी','सप्तमी']:['प्रथमा',CASE[pageScope]];
 const idx=pageScope==='2'?1:pageScope==='6'?2:3;
 const patternRows=PATTERNS.map(row=>pageScope==='mix'?row.slice(1):[row[0],row[idx]]);
 intro.outerHTML=`<section class="case-heading"><p class="eyebrow">${l?'पाठः '+({2:'०२',6:'०६',7:'०७'}[pageScope]):'अभ्यासः'}</p><h1>${title}</h1><p class="case-cue">${l?esc(l.question):'विभक्तिः का? उचितं रूपं चिनोतु।'}</p><div class="case-jumps"><a href="#case-lesson">पठतु</a><a href="#case-practice">अभ्यासं करोतु</a><a class="sheet-link" href="worksheet.html?case=${pageScope}">पत्रे लिखतु · PDF</a></div></section><article class="lesson-block case-lesson" id="case-lesson"><h2>${l?'विभक्तिः कदा भवति?':'उदाहरणानि पश्यतु।'}</h2>${l?`<p>${esc(l.lead)}</p>${EN(l.en)}<div class="lesson-points">${l.points.map(([name,sa,en])=>`<section><h3>${esc(name)}</h3><p>${esc(sa)}</p>${EN(en)}</section>`).join('')}</div>`:`<p>विद्यालय इति मूलरूपम्। वाक्यं पश्यतु। अर्थम् अवगच्छतु।</p><div class="contrast">${TRIO.map((q,i)=>`<div><small>${selected[i]}</small><p>${sentence({template:q.t},q.a,'focusword')}</p></div>`).join('')}</div>${EN('Choose the case from the meaning of the sentence. The mixed exercises use items marked suitable for mixed practice in the existing bank.')}`}<details class="case-patterns"><summary>रूपाणि पश्यतु।</summary><div class="pattern-scroll"><table class="patterns"><thead><tr>${selected.map(x=>`<th>${x}</th>`).join('')}</tr></thead><tbody>${patternRows.map((r,i)=>`<tr class="${i%2?'pl':'sg'}">${r.map(x=>`<td>${x}</td>`).join('')}</tr>`).join('')}</tbody></table></div>${EN('Singular and plural forms are shown in pairs. These are standalone forms before sandhi.')}</details></article>`;
 root.querySelector('.section-rule').id='case-practice';
 root.querySelector('.setup-main h2').hidden=true;
 $('modules').hidden=true;
}
caseNavigation();
