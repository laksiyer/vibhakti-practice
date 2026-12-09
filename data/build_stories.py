"""Original Level 1 retellings. Each {case|given|answer|ending} is an exercise target.
Given = nominative with number, except nominative targets use stem + explicit number.
Keep tags stable after publication; append new targets rather than renumbering existing ones.
"""
import json,re
from pathlib import Path
ROOT=Path(__file__).parent
PAN='https://pustakalaya-org.github.io/tales-folklore/panchatantra-ryder/index.html'
AES='https://www.read.gov/aesop/index.htm'
# Case labels and availability are centralized, not hard-coded in the UI.
CASES=[(1,'प्रथमा',False),(2,'द्वितीया',True),(3,'तृतीया',False),(4,'चतुर्थी',False),(5,'पञ्चमी',False),(6,'षष्ठी',True),(7,'सप्तमी',True),(8,'सम्बोधनम्',False)]
raw=[
('crow-pot','काकः घटः च','The Crow and the Pitcher','Aesop / traditional fable',AES,'काकः','घटः',
'''{1|काक · एकवचनम्|काकः|अ} तृषितः अस्ति।
सः {7|उद्यानम्|उद्याने|अ} जलम् अन्विष्यति।
सः {2|घटः|घटम्|अ} पश्यति।
{7|घटः|घटे|अ} किञ्चित् जलम् अस्ति।
{6|घटः|घटस्य|अ} जलं नीचैः अस्ति।
काकः {2|पाषाणाः|पाषाणान्|अ} आनयति।
सः {3|मुखम्|मुखेन|अ} पाषाणान् {7|घटः|घटे|अ} स्थापयति।
जलं शनैः उपरि आगच्छति।
काकः {5|घटः|घटात्|अ} {2|जलम्|जलम्|अ} पिबति।
सः प्रसन्नः भवति।''',
'The crow is thirsty. He searches for water in a garden. He sees a pot. There is a little water in it, low down. He brings stones and puts them into the pot with his mouth. The water slowly rises. The crow drinks from the pot and is happy.',
[['तृषितः','thirsty'],['अन्विष्यति','searches'],['नीचैः','low down'],['पाषाणः','stone'],['मुखम्','mouth']],'उपायेन कार्यं भवति।'),
('lion-rabbit','सिंहः शशकः च','The Lion and the Hare','Pañcatantra — Numskull and the Rabbit',PAN,'सिंहः','शशकः',
'''{7|वनम्|वने|अ} एकः सिंहः वसति।
सः प्रतिदिनम् {2|पशवः|पशून्|उ} खादति।
सर्वे पशवः भीताः सन्ति।
एकदा एकः शशकः {6|सिंहः|सिंहस्य|अ} समीपं गच्छति।
सः वदति, “{8|सिंहः|सिंह|अ}! अन्यः सिंहः अत्र अस्ति।”
शशकः {4|सिंहः|सिंहाय|अ} एकं कूपं दर्शयति।
सिंहः {7|कूपः|कूपे|अ} स्वस्य रूपं पश्यति।
सः चिन्तयति, “अहम् अन्यं {2|सिंहः|सिंहम्|अ} पश्यामि।”
सिंहः {7|कूपः|कूपे|अ} पतति।
सर्वे पशवः प्रसन्नाः भवन्ति।''',
'A lion lives in a forest and eats animals every day. They are frightened. A hare comes to him and says that another lion is nearby. The hare shows him a well. The lion sees his own reflection and thinks he sees another lion. He falls into the well. The animals are happy.',
[['शशकः','hare'],['भीतः','afraid'],['समीपम्','near'],['कूपः','well'],['रूपम्','image / form']],'बुद्धिः महत्त्वपूर्णा अस्ति।'),
('monkey-croc','वानरः मकरः च','The Monkey and the Crocodile','Pañcatantra — The Monkey and the Crocodile',PAN,'वानरः','मकरः',
'''एकः वानरः {7|वृक्षः|वृक्षे|अ} वसति।
{6|वृक्षः|वृक्षस्य|अ} समीपे नदी अस्ति।
एकः मकरः {7|नदी|नद्याम्|ई} वसति।
वानरः {4|मकरः|मकराय|अ} फलानि ददाति।
मकरः {2|फलानि|फलानि|अ} गृहं नयति।
{6|मकरः|मकरस्य|अ} पत्नी वानरस्य हृदयम् इच्छति।
मकरः {2|वानरः|वानरम्|अ} गृहं नेतुम् इच्छति।
मार्गे सः सत्यं वदति।
वानरः वदति, “मम हृदयं {7|वृक्षः|वृक्षे|अ} अस्ति।”
मकरः पुनः {2|वृक्षः|वृक्षम्|अ} प्रति गच्छति।
वानरः {5|मकरः|मकरात्|अ} दूरं गच्छति।
सः वृक्षम् आरोहति।''',
'A monkey lives in a tree near a river, where a crocodile lives. The monkey gives him fruit to take home. The crocodile’s wife wants the monkey’s heart. The crocodile wants to take the monkey home and tells him the truth on the way. The monkey says his heart is in the tree. The crocodile returns to the tree; the monkey gets away and climbs up.',
[['मकरः','crocodile'],['हृदयम्','heart'],['सत्यम्','truth'],['नेतुम्','to take'],['आरोहति','climbs']],'बुद्धिः अस्मान् रक्षति।'),
('lion-mouse','सिंहः मूषकः च','The Lion and the Mouse','Aesop / traditional fable',AES,'सिंहः','मूषकः',
'''{7|वनम्|वने|अ} एकः सिंहः निद्राति।
एकः मूषकः {6|सिंहः|सिंहस्य|अ} शरीरे धावति।
सिंहः {2|मूषकः|मूषकम्|अ} गृह्णाति।
मूषकः वदति, “{8|सिंहः|सिंह|अ}! मां मा मारय।”
सिंहः मूषकं त्यजति।
एकदा सिंहः {7|जालम्|जाले|अ} पतति।
मूषकः {6|सिंहः|सिंहस्य|अ} शब्दं शृणोति।
सः {3|दन्ताः|दन्तैः|अ} जालं छिनत्ति।
सिंहः {5|जालम्|जालात्|अ} बहिः आगच्छति।
सः {2|मूषकः|मूषकम्|अ} पश्यति।
मूषकः सिंहस्य मित्रं भवति।''',
'A lion sleeps in the forest. A mouse runs over his body. The lion catches the mouse, who asks not to be killed. The lion lets him go. One day the lion falls into a net. The mouse hears him, cuts the net with his teeth, and the lion comes out. The mouse becomes the lion’s friend.',
[['मूषकः','mouse'],['गृह्णाति','catches'],['जालम्','net'],['छिनत्ति','cuts'],['दन्तः','tooth']],'लघुः अपि जनः साहाय्यं करोति।'),
('fox-grapes','शृगालः द्राक्षाः च','The Fox and the Grapes','Aesop / traditional fable',AES,'शृगालः','द्राक्षाः',
'''एकः शृगालः {7|उद्यानम्|उद्याने|अ} भ्रमति।
सः {2|द्राक्षाः|द्राक्षाः|आ} पश्यति।
{7|लता|लतायाम्|आ} अनेकाः द्राक्षाः सन्ति।
शृगालः {6|द्राक्षाः|द्राक्षाणाम्|आ} समीपं गच्छति।
द्राक्षाः उपरि सन्ति।
सः वारं वारम् उत्पतति।
सः {2|द्राक्षाः|द्राक्षाः|आ} न प्राप्नोति।
सः वदति, “द्राक्षाः अम्लाः सन्ति।”
सः {5|उद्यानम्|उद्यानात्|अ} बहिः गच्छति।''',
'A fox walks in a garden. He sees many grapes on a vine and goes near them. They are high up. He jumps again and again but cannot reach them. He says the grapes are sour and leaves the garden.',
[['शृगालः','jackal; fox in this adaptation'],['द्राक्षा','grape'],['लता','vine'],['उत्पतति','jumps'],['अम्लः','sour']],'सत्यं वदामः।'),
('school-book','विद्यालये एकं दिनम्','A Day at School','Original classroom story','','बालिका','पुस्तकम्',
'''{1|बालिका · एकवचनम्|बालिका|आ} प्रातः उत्तिष्ठति।
सा {2|विद्यालयः|विद्यालयम्|अ} गच्छति।
{7|कक्षा|कक्षायाम्|आ} छात्राः सन्ति।
सा {6|मित्रम्|मित्रस्य|अ} समीपे उपविशति।
अध्यापिका {2|कथा|कथाम्|आ} वदति।
बालिका {3|लेखनी|लेखन्या|ई} वाक्यानि लिखति।
सा {4|मित्रम्|मित्राय|अ} एकं पुस्तकं ददाति।
{7|पुस्तकम्|पुस्तके|अ} चित्राणि सन्ति।
सा {2|चित्राणि|चित्राणि|अ} पश्यति।
सा {5|विद्यालयः|विद्यालयात्|अ} गृहं गच्छति।
{7|गृहम्|गृहे|अ} सा {6|अम्बा|अम्बायाः|आ} समीपे कथां वदति।''',
'A girl gets up in the morning and goes to school. In class she sits near her friend. The teacher tells a story. The girl writes sentences with a pen, gives her friend a book and looks at the pictures. She returns home and tells the story near her mother.',
[['उत्तिष्ठति','gets up'],['समीपे','near'],['उपविशति','sits'],['लेखनी','pen'],['चित्रम्','picture']],'प्रतिदिनं किञ्चित् पठामः।')]
from story_batch2 import EXTRA
original_comprehension={
'crow-pot':[['काकः किम् अन्विष्यति?','जलम् अन्विष्यति।'],['काकः घटे किं स्थापयति?','पाषाणान् स्थापयति।'],['अन्ते काकः किं करोति?','जलं पिबति।']],
'lion-rabbit':[['सिंहः कुत्र वसति?','वने वसति।'],['शशकः किं दर्शयति?','कूपं दर्शयति।'],['सिंहः कुत्र पतति?','कूपे पतति।']],
'monkey-croc':[['वानरः कुत्र वसति?','वृक्षे वसति।'],['वानरः मकराय किं ददाति?','फलानि ददाति।'],['मकरस्य पत्नी किम् इच्छति?','वानरस्य हृदयम् इच्छति।']],
'lion-mouse':[['सिंहः कं गृह्णाति?','मूषकं गृह्णाति।'],['सिंहः कुत्र पतति?','जाले पतति।'],['मूषकः किं छिनत्ति?','जालं छिनत्ति।']],
'fox-grapes':[['शृगालः काः पश्यति?','द्राक्षाः पश्यति।'],['द्राक्षाः कुत्र सन्ति?','लतायां सन्ति।'],['अन्ते शृगालः किं वदति?','द्राक्षाः अम्लाः सन्ति इति वदति।']],
'school-book':[['बालिका कुत्र गच्छति?','विद्यालयं गच्छति।'],['अध्यापिका किं वदति?','कथां वदति।'],['पुस्तके कानि सन्ति?','चित्राणि सन्ति।']]
}
extra_comprehension={r[0]:r[-1] for r in EXTRA}
raw.extend(r[:-1] for r in EXTRA)
# Explicit gender is not needed for rendering; case and ending are independent fields.
pattern=re.compile(r'\{([^{}]+)\}')
stories=[]
for sid,title,en,source,url,icon1,icon2,text,translation,gloss,moral in raw:
    sentences=[]; count=0
    for line in text.splitlines():
        segs=[]; pos=0
        for m in pattern.finditer(line):
            if m.start()>pos: segs.append(line[pos:m.start()])
            case,given,answer,ending=m.group(1).split('|'); count+=1
            segs.append(dict(id=f'{sid}-{count:02}',case=int(case),given=given,answer=answer,ending=ending)); pos=m.end()
        if pos<len(line): segs.append(line[pos:])
        sentences.append(segs)
    stories.append(dict(id=sid,title=title,title_en=en,source=source,source_url=url,art=[icon1,icon2],sentences=sentences,english=translation,glossary=gloss,moral=moral,review_status='teacher_review_pending', batch=1 if sid in original_comprehension else 2, comprehension=(original_comprehension | extra_comprehension)[sid]))
obj=dict(schema_version=1,cases=[dict(id=i,label=l,active=a) for i,l,a in CASES],stories=stories)
for s in stories:
    targets=[x for sent in s['sentences'] for x in sent if isinstance(x,dict)]
    assert len({t['id'] for t in targets})==len(targets)
    assert all(t['case'] in range(1,9) and t['answer'] for t in targets)
    assert all(any(t['case']==c for t in targets) for c in [2,6,7])
text=json.dumps(obj,ensure_ascii=False,indent=2)
(ROOT/'stories.json').write_text(text+'\n',encoding='utf8')
(ROOT/'stories.js').write_text('window.STORY_BANK = '+text+';\n',encoding='utf8')
print(len(stories),'stories;',sum(isinstance(x,dict) for s in stories for l in s['sentences'] for x in l),'targets')
