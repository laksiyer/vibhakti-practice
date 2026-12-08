"""Structural/consistency tests, not an independent Sanskrit grammatical validator."""
import json,csv,runpy,unicodedata,collections,re,hashlib,sys
from pathlib import Path
p=Path(__file__).parent
ctx=runpy.run_path(str(p/'build_bank.py'))
rows=json.loads((p/'questions.json').read_text()); b=json.loads((p/'basics.json').read_text()); N=ctx['N']
assert rows
assert len({r['id'] for r in rows})==len(rows)
assert len({(r['vibhakti'],r['lemma_display'],r['template']) for r in rows})==len(rows)
for r in rows:
    assert r['template'].count('@')==1,r['id']
    assert r['answer'] in r['accepted_answers'],r['id']
    assert len(set(r['distractors']))==len(r['distractors']) and len(r['distractors'])>=2,r['id']
    assert not set(r['accepted_answers']) & set(r['distractors']),r['id']
    assert r['review_status']=='editorial_draft',r['id']
    for s in [r['template'],r['answer'],r['lemma_display'],*r['distractors']]: assert unicodedata.normalize('NFC',s)==s,(r['id'],s)
    if r['stem_class']=='verb': continue
    assert r['number'] in ['sg','pl'] and r['gender'] in ['m','f','n']
    key=r['id'].split('-')[1]; forms=N[key][r['number']]; caseindex={2:1,6:2,7:3}[r['vibhakti']]
    assert forms[caseindex]==r['answer'] and forms[0]==r['lemma_display'],r['id']
    assert set(r['distractors'])<=set(forms),r['id']
    assert r['stem_class']==N[key]['stem_class'] and r['gender']==N[key]['gender']
    if r['vibhakti']==7: assert r['relation'] in ['location','time']
    if r['mixed_ok']: assert r['relation'] not in ['destination','time']
assert (p/'questions.js').read_text()=='window.QUESTION_BANK = '+json.dumps(rows,ensure_ascii=False,indent=2)+';\n'
assert (p/'basics.js').read_text()=='window.BASICS_DATA = '+json.dumps(b,ensure_ascii=False,indent=2)+';\n'
assert len({n['base'] for n in b['nouns']})==len(b['nouns'])
assert len({v['root'] for v in b['verbs']})==len(b['verbs'])
forms={}
for n in b['nouns']:
    for f in n['forms']:
        assert f not in forms or forms[f]==n['base'],(f,forms[f],n['base'])
        forms[f]=n['base']
for n in b['nouns']:
    ending=n['base'][-1]; signs={'ा':'आ','ि':'इ','ी':'ई','ु':'उ','ू':'ऊ','ृ':'ऋ','ो':'ओ','ौ':'औ'}
    assert (signs.get(ending,'अ')==n['vowel']),n['base']
# Reviewer export with stable IDs and separate blank approval field.
def digest(row): return hashlib.sha256(json.dumps(row,ensure_ascii=False,sort_keys=True).encode('utf8')).hexdigest()
cols=['id','revision_hash','vibhakti','gender','number','stem_class','relation','lemma_display','template','answer','completed_sentence','distractors','mixed_ok','source','review_status','teacher_decision','teacher_notes']
with (p/'teacher_review.tsv').open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=cols,delimiter='\t');w.writeheader()
    for r in rows:
        out={k:r.get(k,'') for k in cols};out.update(revision_hash=digest(r),completed_sentence=r['template'].replace('@',r['answer']),distractors=' | '.join(r['distractors']));w.writerow(out)
with (p/'basics_review.tsv').open('w',encoding='utf-8',newline='') as f:
    w=csv.writer(f,delimiter='\t');w.writerow(['kind','base_or_root','revision_hash','gender','vowel','forms','meaning','review_status','teacher_decision','teacher_notes'])
    for n in b['nouns']:w.writerow(['noun',n['base'],digest(n),n['gender'],n['vowel'],' | '.join(n['forms']),n['gloss'],n['review_status'],'',''])
    for v in b['verbs']:w.writerow(['verb',v['root'],digest(v),'','',' | '.join(v['forms']),v['gloss'],v['review_status'],'',''])
print('PASS: unique IDs, no duplicate prompt keys, one blank, valid answer sets, same-number distractors, paradigm consistency, NFC, JSON/JS parity, locative scope, foundations base and ending labels.')
print('Bank:',collections.Counter('verb' if r['stem_class']=='verb' else r['vibhakti'] for r in rows))
print('Mixed:',collections.Counter(r['vibhakti'] for r in rows if r['mixed_ok']))
print('Teacher approval: pending. Independent morphological validation: not run.')

# Optional explicit release gate. Keep decisions in a separate file; generated sheets can be rebuilt.
# TSV columns: id, revision_hash, decision. For foundations use noun:<base> or verb:<root>.
if '--release' in sys.argv:
    required={r['id']:digest(r) for r in rows}
    required.update({'noun:'+n['base']:digest(n) for n in b['nouns']})
    required.update({'verb:'+v['root']:digest(v) for v in b['verbs']})
    approved={}
    decisions=p/'teacher_decisions.tsv'
    if decisions.exists():
        with decisions.open(encoding='utf8') as f:
            for item in csv.DictReader(f,delimiter='\t'):
                if item['decision']=='approved': approved[item['id']]=item['revision_hash']
    missing=[key for key,h in required.items() if approved.get(key)!=h]
    if missing: raise SystemExit(f'RELEASE BLOCKED: {len(missing)} missing or stale teacher approvals. First ten: {missing[:10]}')
    print('Data approval gate: PASS. Separately review lesson text, visuals, and slot-machine combinations before publishing.')
