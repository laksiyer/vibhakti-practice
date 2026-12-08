# Original authored examples. Paradigms: nominative, accusative, genitive, locative.
import json
from pathlib import Path
N={}
def noun(key,gender,stem,sg,pl):
    N[key]={'gender':gender,'stem_class':stem,'sg':sg.split('|'),'pl':pl.split('|')}
noun('boy','m','a','बालकः|बालकम्|बालकस्य|बालके','बालकाः|बालकान्|बालकानाम्|बालकेषु')
noun('student','m','a','छात्रः|छात्रम्|छात्रस्य|छात्रे','छात्राः|छात्रान्|छात्राणाम्|छात्रेषु')
noun('teacher','m','a','शिक्षकः|शिक्षकम्|शिक्षकस्य|शिक्षके','शिक्षकाः|शिक्षकान्|शिक्षकाणाम्|शिक्षकेषु')
noun('road','m','a','मार्गः|मार्गम्|मार्गस्य|मार्गे','मार्गाः|मार्गान्|मार्गाणाम्|मार्गेषु')
noun('tree','m','a','वृक्षः|वृक्षम्|वृक्षस्य|वृक्षे','वृक्षाः|वृक्षान्|वृक्षाणाम्|वृक्षेषु')
noun('village','m','a','ग्रामः|ग्रामम्|ग्रामस्य|ग्रामे','ग्रामाः|ग्रामान्|ग्रामाणाम्|ग्रामेषु')
noun('school','m','a','विद्यालयः|विद्यालयम्|विद्यालयस्य|विद्यालये','विद्यालयाः|विद्यालयान्|विद्यालयानाम्|विद्यालयेषु')
noun('market','m','a','आपणः|आपणम्|आपणस्य|आपणे','आपणाः|आपणान्|आपणानाम्|आपणेषु')
noun('pot','m','a','घटः|घटम्|घटस्य|घटे','घटाः|घटान्|घटानाम्|घटेषु')
noun('mountain','m','a','पर्वतः|पर्वतम्|पर्वतस्य|पर्वते','पर्वताः|पर्वतान्|पर्वतानाम्|पर्वतेषु')
noun('picture','n','a','चित्रम्|चित्रम्|चित्रस्य|चित्रे','चित्राणि|चित्राणि|चित्राणाम्|चित्रेषु')
noun('book','n','a','पुस्तकम्|पुस्तकम्|पुस्तकस्य|पुस्तके','पुस्तकानि|पुस्तकानि|पुस्तकानाम्|पुस्तकेषु')
noun('fruit','n','a','फलम्|फलम्|फलस्य|फले','फलानि|फलानि|फलानाम्|फलेषु')
noun('house','n','a','गृहम्|गृहम्|गृहस्य|गृहे','गृहाणि|गृहाणि|गृहाणाम्|गृहेषु')
noun('garden','n','a','उद्यानम्|उद्यानम्|उद्यानस्य|उद्याने','उद्यानानि|उद्यानानि|उद्यानानाम्|उद्यानेषु')
noun('temple','n','a','मन्दिरम्|मन्दिरम्|मन्दिरस्य|मन्दिरे','मन्दिराणि|मन्दिराणि|मन्दिराणाम्|मन्दिरेषु')
noun('cloth','n','a','वस्त्रम्|वस्त्रम्|वस्त्रस्य|वस्त्रे','वस्त्राणि|वस्त्राणि|वस्त्राणाम्|वस्त्रेषु')
noun('flower','n','a','पुष्पम्|पुष्पम्|पुष्पस्य|पुष्पे','पुष्पाणि|पुष्पाणि|पुष्पाणाम्|पुष्पेषु')
noun('plate','n','a','पात्रम्|पात्रम्|पात्रस्य|पात्रे','पात्राणि|पात्राणि|पात्राणाम्|पात्रेषु')
noun('city','n','a','नगरम्|नगरम्|नगरस्य|नगरे','नगराणि|नगराणि|नगराणाम्|नगरेषु')
noun('girl','f','aa','बालिका|बालिकाम्|बालिकायाः|बालिकायाम्','बालिकाः|बालिकाः|बालिकानाम्|बालिकासु')
noun('story','f','aa','कथा|कथाम्|कथायाः|कथायाम्','कथाः|कथाः|कथानाम्|कथासु')
noun('class','f','aa','कक्षा|कक्षाम्|कक्षायाः|कक्षायाम्','कक्षाः|कक्षाः|कक्षाणाम्|कक्षासु')
noun('schoolf','f','aa','पाठशाला|पाठशालाम्|पाठशालायाः|पाठशालायाम्','पाठशालाः|पाठशालाः|पाठशालानाम्|पाठशालासु')
noun('gardenf','f','aa','वाटिका|वाटिकाम्|वाटिकायाः|वाटिकायाम्','वाटिकाः|वाटिकाः|वाटिकानाम्|वाटिकासु')
noun('box','f','aa','पेटिका|पेटिकाम्|पेटिकायाः|पेटिकायाम्','पेटिकाः|पेटिकाः|पेटिकानाम्|पेटिकासु')
noun('garland','f','aa','माला|मालाम्|मालायाः|मालायाम्','मालाः|मालाः|मालानाम्|मालासु')
noun('sister','f','ii','भगिनी|भगिनीम्|भगिन्याः|भगिन्याम्','भगिन्यः|भगिनीः|भगिनीनाम्|भगिनीषु')
noun('river','f','ii','नदी|नदीम्|नद्याः|नद्याम्','नद्यः|नदीः|नदीनाम्|नदीषु')
noun('pen','f','ii','लेखनी|लेखनीम्|लेखन्याः|लेखन्याम्','लेखन्यः|लेखनीः|लेखनीनाम्|लेखनीषु')
noun('bottle','f','ii','कूपी|कूपीम्|कूप्याः|कूप्याम्','कूप्यः|कूपीः|कूपीनाम्|कूपीषु')
noun('street','f','ii','वीथी|वीथीम्|वीथ्याः|वीथ्याम्','वीथ्यः|वीथीः|वीथीनाम्|वीथीषु')
noun('poet','m','i','कविः|कविम्|कवेः|कवौ','कवयः|कवीन्|कवीनाम्|कविषु')
noun('guru','m','u','गुरुः|गुरुम्|गुरोः|गुरौ','गुरवः|गुरून्|गुरूणाम्|गुरुषु')
noun('father','m','r','पिता|पितरम्|पितुः|पितरि','पितरः|पितॄन्|पितॄणाम्|पितृषु')
noun('mother','f','r','माता|मातरम्|मातुः|मातरि','मातरः|मातॄः|मातॄणाम्|मातृषु')
# case, noun, number, context, relation, template. The blank is exactly one target.
raw='''2|book|sg|विद्यालयः|object|अहं @ पठित्वा मित्राय ददामि ।
2|student|pl|विद्यालयः|object|शिक्षकः @ आह्वयति ।
2|pen|sg|विद्यालयः|object|सा @ स्वीकरोति, पत्रं लिखति ।
2|picture|pl|विद्यालयः|object|छात्राः @ रचयन्ति ।
2|teacher|sg|विद्यालयः|object|बालकः @ नमति ।
2|story|pl|विद्यालयः|object|अध्यापिका @ कथयति ।
2|school|sg|विद्यालयः|destination|वयं बसयानेन @ गच्छामः ।
2|girl|pl|विद्यालयः|object|अध्यापिका @ पश्यति ।
2|pen|pl|विद्यालयः|upapada|@ विना कथं लिखामः ?
2|fruit|pl|आपणः|object|सः @ क्रीणाति ।
2|market|sg|आपणः|destination|माता @ गच्छति ।
2|cloth|sg|आपणः|object|अहं @ स्वीकरोमि ।
2|bottle|pl|आपणः|object|महिला @ क्रीणाति ।
2|box|sg|आपणः|object|बालिका @ उद्घाटयति ।
2|garland|pl|उत्सवः|object|महिलाः @ रचयन्ति ।
2|temple|sg|उत्सवः|upapada|@ परितः दीपाः सन्ति ।
2|flower|sg|उत्सवः|object|बालकः @ देवाय ददाति ।
2|gardenf|sg|उत्सवः|destination|अतिथयः @ गच्छन्ति ।
2|road|sg|यात्रा|upapada|@ उभयतः वृक्षाः सन्ति ।
2|river|sg|यात्रा|destination|कृषकः @ गच्छति ।
2|mountain|pl|यात्रा|object|वयं दूरात् @ पश्यामः ।
2|village|pl|यात्रा|destination|यात्रिकाः क्रमशः @ गच्छन्ति ।
2|street|sg|यात्रा|upapada|@ उभयतः गृहाणि सन्ति ।
2|tree|pl|उद्यानम्|object|बालकाः @ गणयन्ति ।
2|garden|sg|उद्यानम्|destination|सा गृहात् @ गच्छति ।
2|flower|pl|उद्यानम्|object|मालाकारः @ चिनोति ।
2|sister|sg|गृहम्|object|अहं @ आह्वयामि ।
2|plate|pl|गृहम्|object|वयं @ प्रक्षालयामः ।
2|house|sg|गृहम्|destination|सायंकाले सः @ आगच्छति ।
2|bottle|sg|गृहम्|object|बालिका @ पूरयति ।
2|guru|sg|विद्यालयः|object|शिष्यः @ नमति ।
2|guru|pl|विद्यालयः|object|वयं @ स्मरामः ।
2|poet|pl|उत्सवः|object|सञ्चालकः @ आह्वयति ।
2|poet|sg|उत्सवः|object|बालकः @ पश्यति ।
2|father|sg|गृहम्|object|पुत्रः @ पश्यति ।
2|mother|pl|विद्यालयः|object|शिक्षिका @ आह्वयति ।
2|mother|sg|गृहम्|object|बालिका @ नमति ।
2|father|pl|विद्यालयः|object|छात्राः @ पश्यन्ति ।
6|book|sg|विद्यालयः|relation|@ आवरणं नीलम् अस्ति ।
6|student|pl|विद्यालयः|relation|@ नामानि पट्टिकायां सन्ति ।
6|pen|sg|विद्यालयः|relation|@ वर्णः कृष्णः अस्ति ।
6|teacher|sg|विद्यालयः|relation|एतत् @ आसनम् अस्ति ।
6|girl|pl|विद्यालयः|relation|@ गीतं मधुरम् अस्ति ।
6|school|sg|विद्यालयः|position|@ पुरतः एकः वृक्षः अस्ति ।
6|story|pl|विद्यालयः|relation|वयं @ श्रवणं कुर्मः ।
6|fruit|pl|आपणः|relation|@ मूल्यं वदतु ।
6|bottle|pl|आपणः|relation|@ वर्णाः भिन्नाः सन्ति ।
6|cloth|sg|आपणः|relation|@ मूल्यं किम् ?
6|box|pl|आपणः|relation|सः @ गणनां करोति ।
6|garland|sg|उत्सवः|relation|@ वर्णः सुन्दरः अस्ति ।
6|temple|sg|उत्सवः|position|@ पृष्ठतः उद्यानम् अस्ति ।
6|flower|sg|उत्सवः|relation|@ गन्धः मनोहरः अस्ति ।
6|road|sg|यात्रा|position|@ अन्ते मन्दिरम् अस्ति ।
6|river|pl|यात्रा|relation|@ जलं शीतलम् अस्ति ।
6|mountain|pl|यात्रा|relation|@ चित्राणि अत्र सन्ति ।
6|tree|pl|उद्यानम्|position|@ अधः जनाः उपविशन्ति ।
6|garden|sg|उद्यानम्|relation|@ द्वारं पश्यतु ।
6|gardenf|pl|उद्यानम्|relation|@ स्वच्छता आवश्यकी अस्ति ।
6|sister|sg|गृहम्|relation|एतत् मम @ पुस्तकम् अस्ति ।
6|plate|pl|गृहम्|relation|@ प्रक्षालनं कः करोति ?
6|house|sg|गृहम्|position|@ पुरतः वाहनम् अस्ति ।
6|sister|pl|गृहम्|relation|@ मेलनम् अद्य अस्ति ।
6|guru|sg|विद्यालयः|relation|@ वचनं स्मरामि ।
6|poet|pl|विद्यालयः|relation|@ रचनाः पठामः ।
6|father|sg|गृहम्|relation|एतत् मम @ वाहनम् अस्ति ।
6|mother|sg|गृहम्|relation|मम @ नाम रमा ।
6|guru|pl|उत्सवः|relation|@ सम्मानः भवति ।
6|father|pl|विद्यालयः|relation|@ मेलनं रविवासरे भवति ।
7|book|sg|विद्यालयः|location|@ एकं चित्रम् अस्ति ।
7|class|pl|विद्यालयः|location|@ छात्राः पठन्ति ।
7|pen|sg|विद्यालयः|location|@ मषी अस्ति ।
7|schoolf|pl|विद्यालयः|location|@ बालकाः संस्कृतं पठन्ति ।
7|box|sg|विद्यालयः|location|@ लेखन्यः सन्ति ।
7|school|sg|विद्यालयः|location|@ क्रीडोत्सवः भवति ।
7|market|pl|आपणः|location|@ बहूनि वस्त्राणि सन्ति ।
7|bottle|sg|आपणः|location|@ तैलम् अस्ति ।
7|bottle|pl|आपणः|location|@ जलं स्थापयतु ।
7|box|pl|आपणः|location|@ फलानि सन्ति ।
7|cloth|sg|आपणः|location|@ रेखाः सन्ति ।
7|temple|pl|उत्सवः|location|@ दीपाः ज्वलन्ति ।
7|garland|sg|उत्सवः|location|@ श्वेतानि पुष्पाणि सन्ति ।
7|flower|pl|उत्सवः|location|@ भ्रमराः सन्ति ।
7|road|pl|यात्रा|location|@ वाहनानि चलन्ति ।
7|river|sg|यात्रा|location|@ नौका चलति ।
7|mountain|sg|यात्रा|location|@ हिमम् अस्ति ।
7|street|pl|यात्रा|location|@ जनाः भ्रमन्ति ।
7|city|pl|यात्रा|location|@ रेलस्थानकानि सन्ति ।
7|tree|pl|उद्यानम्|location|@ पक्षिणः सन्ति ।
7|garden|sg|उद्यानम्|location|@ बालकाः क्रीडन्ति ।
7|gardenf|pl|उद्यानम्|location|@ पुष्पाणि विकसन्ति ।
7|river|pl|उद्यानम्|location|@ मत्स्याः तरन्ति ।
7|plate|sg|गृहम्|location|@ भोजनम् अस्ति ।
7|house|pl|गृहम्|location|@ दीपाः सन्ति ।
7|pot|sg|गृहम्|location|@ जलम् अस्ति ।
7|house|sg|गृहम्|location|@ अतिथयः सन्ति ।
7|street|sg|गृहम्|location|@ बालकः धावति ।
7|village|pl|यात्रा|location|@ तडागाः सन्ति ।
7|class|sg|विद्यालयः|location|@ अध्यापकः पाठयति ।
2|teacher|sg|विद्यालयः|double|बालकः @ प्रश्नं पृच्छति ।
2|student|pl|विद्यालयः|double|अध्यापिका @ प्रश्नं पृच्छति ।
2|picture|sg|गृहम्|nonfinite|बालिका @ दृष्ट्वा हसति ।
2|book|pl|विद्यालयः|nonfinite|छात्राः @ पठितुम् इच्छन्ति ।
2|school|sg|विद्यालयः|nonfinite|बालकः @ गत्वा पठति ।
2|flower|pl|उद्यानम्|nonfinite|सा @ आनीय मालां रचयति ।'''
rows=[]
ix={2:1,6:2,7:3}
for line in raw.splitlines():
    c,k,num,scene,rel,sentence=line.split('|'); c=int(c); n=N[k]; forms=n[num]; answer=forms[ix[c]]
    alt=list(dict.fromkeys([x for x in forms + [n['pl' if num=='sg' else 'sg'][ix[c]]] if x!=answer]))
    assert len(alt)>=3,(line,alt)
    # Stable original IDs. Never reuse these after publication.
    ident=f'v{c}-{k}-{num}-{len(rows)+1:03d}'
    rows.append(dict(id=ident,vibhakti=c,stem_class=n['stem_class'],gender=n['gender'],number=num,lemma_display=forms[0],answer=answer,accepted_answers=[answer],distractors=alt,template=sentence,scene=scene,relation=rel,base_difficulty=2 if n['stem_class'] in ['i','u','r'] or rel=='upapada' else 1,source='original'))
# Additional, original verb-form exercises; case remains 2 for curriculum grouping but excluded from case-identification mode.
verbs=[
('ktva','बालिका पत्रं @ मित्राय ददाति ।','लिख्','लिखित्वा',['लिखितुम्','लिखति','लिखन्ती'],'लेखनं प्रथमं, दानं ततः ।'),
('ktva','सः फलं @ जलं पिबति ।','खाद्','खादित्वा',['खादितुम्','खादति','खादन्'],'खादनं प्रथमं, पानं ततः ।'),
('ktva','अहं पाठं @ क्रीडामि ।','पठ्','पठित्वा',['पठितुम्','पठामि','पठन्'],'पठनं प्रथमं, क्रीडा ततः ।'),
('lyap','माता वस्त्राणि @ गृहं गच्छति ।','स्वी + कृ','स्वीकृत्य',['स्वीकर्तुम्','स्वीकरोति','कृत्वा'],'उपसर्गयुक्तः धातुः ।'),
('lyap','छात्राः कक्षायाम् @ पाठं शृण्वन्ति ।','उप + विश्','उपविश्य',['उपवेष्टुम्','उपविशन्ति','विशित्वा'],'उपवेशनं प्रथमं, श्रवणं ततः ।'),
('lyap','सः पुष्पाणि @ मालां रचयति ।','आ + नी','आनीय',['आनेतुम्','आनयति','नीत्वा'],'आनयनं प्रथमं, रचना ततः ।'),
('tumun','बालकः पुस्तकं @ पुस्तकालयं गच्छति ।','पठ्','पठितुम्',['पठित्वा','पठति','पठन्'],'किमर्थं गच्छति ? पठनार्थम् ।'),
('tumun','अहं संस्कृतं @ इच्छामि ।','वद्','वदितुम्',['वदित्वा','वदामि','वदन्'],'किं कर्तुम् इच्छामि ?'),
('tumun','सा पत्रं @ लेखनीं स्वीकरोति ।','लिख्','लेखितुम्',['लिखित्वा','लिखति','लिखन्ती'],'किमर्थं लेखनीं स्वीकरोति ? लेखनार्थम् ।'),
('tumun','वयं चित्रं @ शक्नुमः ।','दृश्','द्रष्टुम्',['दृष्ट्वा','पश्यामः','पश्यन्तः'],'किं कर्तुं शक्नुमः ?'),
('tumun','बालिका जलं @ कूपीम् आनयति ।','पा','पातुम्',['पीत्वा','पिबति','पिबन्ती'],'किमर्थं कूपीम् आनयति ? पानार्थम् ।'),
('tumun','सः गुरुं @ आश्रमं गच्छति ।','नम्','नन्तुम्',['नत्वा','नमति','नमन्'],'किमर्थम् आश्रमं गच्छति ?')]
# Prefer unambiguous purpose/sequence: label the required form in the task.
for i,(rel,t,lemma,ans,alts,hint) in enumerate(verbs,1):
    rows.append(dict(id=f'v2-verb-{i:02}',vibhakti=2,stem_class='verb',gender='',number='',lemma_display=lemma,answer=ans,accepted_answers=[ans],distractors=alts,template=t,scene='क्रियापदानि',relation=rel,base_difficulty=2,source='original',hint=hint))
# Correct the optional stem spelling in the one verb question: लेखितुम् is standard (लिखितुम् also attested/used).
# Use a less ambiguous dhatu instead of testing disputed variants.
for r in rows:
    if r['id']=='v2-verb-09':
        r.update(template='सा श्लोकं @ पुस्तकं स्वीकरोति ।',lemma_display='स्मृ',answer='स्मर्तुम्',accepted_answers=['स्मर्तुम्'],distractors=['स्मृत्वा','स्मरति','स्मरन्ती'],hint='किमर्थं पुस्तकं स्वीकरोति ? स्मरणार्थम् ।')
    if r['id']=='v2-verb-12':
        r.update(template='सः गुरुं @ आश्रमं गच्छति ।',lemma_display='दृश्',answer='द्रष्टुम्',accepted_answers=['द्रष्टुम्'],distractors=['दृष्ट्वा','पश्यति','पश्यन्'],hint='किमर्थम् आश्रमं गच्छति ?')
Path(__file__).with_name('questions.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf8')
Path(__file__).with_name('questions.js').write_text('window.QUESTION_BANK = '+json.dumps(rows,ensure_ascii=False,indent=2)+';\n',encoding='utf8')
print(len(rows))
