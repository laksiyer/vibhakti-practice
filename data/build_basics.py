"""Curated introductory vocabulary; not a corpus extraction. Each form is standalone."""
import json
from pathlib import Path
# base | gender | last vowel | gloss | sample forms (nominative, accusative/genitive/locative as taught)
raw='''राम|m|अ|Rama|रामः रामम् रामस्य रामे
बालक|m|अ|boy|बालकः बालकम् बालकस्य बालकेषु
वृक्ष|m|अ|tree|वृक्षः वृक्षान् वृक्षस्य वृक्षेषु
विद्यालय|m|अ|school|विद्यालयः विद्यालयम् विद्यालयस्य विद्यालये
मार्ग|m|अ|road|मार्गः मार्गम् मार्गाणाम् मार्गेषु
फल|n|अ|fruit|फलम् फलानि फलस्य फलेषु
पुस्तक|n|अ|book|पुस्तकम् पुस्तकानि पुस्तकस्य पुस्तके
गृह|n|अ|house|गृहम् गृहाणि गृहस्य गृहेषु
चित्र|n|अ|picture|चित्रम् चित्राणि चित्रस्य चित्रे
पुष्प|n|अ|flower|पुष्पम् पुष्पाणि पुष्पस्य पुष्पेषु
बालिका|f|आ|girl|बालिका बालिकाम् बालिकायाः बालिकासु
लता|f|आ|creeper|लता लताम् लतायाः लतासु
कथा|f|आ|story|कथा कथाम् कथानाम् कथासु
माला|f|आ|garland|माला मालाम् मालायाः मालासु
वाटिका|f|आ|garden|वाटिका वाटिकाम् वाटिकायाः वाटिकासु
सभा|f|आ|assembly|सभा सभाम् सभायाः सभासु
लेखनी|f|ई|pen|लेखनी लेखनीम् लेखन्याः लेखनीषु
नदी|f|ई|river|नदी नदीम् नद्याः नदीषु
भगिनी|f|ई|sister|भगिनी भगिनीम् भगिन्याः भगिनीषु
देवी|f|ई|goddess|देवी देवीम् देव्याः देवीषु
घटी|f|ई|clock|घटी घटीम् घट्याः घटीषु
लक्ष्मी|f|ई|Lakshmi|लक्ष्मीः लक्ष्मीम् लक्ष्म्याः लक्ष्म्याम्
हरि|m|इ|Hari|हरिः हरिम् हरेः हरौ
कवि|m|इ|poet|कविः कविम् कवेः कविषु
मुनि|m|इ|sage|मुनिः मुनिम् मुनेः मुनिषु
अग्नि|m|इ|fire|अग्निः अग्निम् अग्नेः अग्नौ
मति|f|इ|thought|मतिः मतिम् मतीनाम् मतिषु
वारि|n|इ|water|वारि वारिणः वारिणि
गुरु|m|उ|teacher|गुरुः गुरुम् गुरोः गुरुषु
शिशु|m|उ|child|शिशुः शिशुम् शिशोः शिशुषु
विष्णु|m|उ|Vishnu|विष्णुः विष्णुम् विष्णोः विष्णौ
धेनु|f|उ|cow|धेनुः धेनुम् धेनूनाम् धेनुषु
मधु|n|उ|honey|मधु मधुनः मधुनि
वधू|f|ऊ|bride|वधूः वधूम् वध्वाः वधूषु
पितृ|m|ऋ|father|पिता पितरम् पितुः पितरि
मातृ|f|ऋ|mother|माता मातरम् मातुः मातरि
भ्रातृ|m|ऋ|brother|भ्राता भ्रातरम् भ्रातुः भ्रातरि
कर्तृ|m|ऋ|doer|कर्ता कर्तारम् कर्तुः कर्तरि
गो|f|ओ|cow|गौः गाम् गोः गोषु
नौ|f|औ|boat|नौः नावम् नावः नौषु'''
# लक्ष्मी has special nominative variants in teaching usage; use unambiguous inflected examples only.
nouns=[]
for line in raw.splitlines():
    b,g,v,en,forms=line.split('|'); nouns.append({'base':b,'gender':g,'vowel':v,'gloss':en,'forms':forms.split(),'review_status':'editorial_draft'})
for n in nouns:
    if n['base']=='लक्ष्मी': n['forms']=['लक्ष्मीम्','लक्ष्म्याः','लक्ष्म्याम्']
# Avoid ambiguity of गो as both genders for gender identification.
for n in nouns:
    if n['base']=='गो': n['gender_quiz']=False
verbs=[('पठ्','पठति पठन्ति पठामि','read'),('लिख्','लिखति लिखन्ति लिखामि','write'),('खाद्','खादति खादन्ति खादामि','eat'),('गम्','गच्छति गच्छन्ति गच्छामि','go'),('दृश्','पश्यति पश्यन्ति पश्यामि','see'),('वद्','वदति वदन्ति वदामि','speak'),('कृ','करोति कुर्वन्ति करोमि','do'),('भू','भवति भवन्ति भवामि','become'),('हस्','हसति हसन्ति हसामि','laugh'),('क्रीड्','क्रीडति क्रीडन्ति क्रीडामि','play'),('धा','दधाति दधति दधामि','put'),('पा','पिबति पिबन्ति पिबामि','drink'),('दा','ददाति ददति ददामि','give'),('स्था','तिष्ठति तिष्ठन्ति तिष्ठामि','stand')]
data={'nouns':nouns,'verbs':[{'root':r,'forms':f.split(),'gloss':e,'review_status':'editorial_draft'} for r,f,e in verbs], 'indeclinables':['अत्र','तत्र','अद्य','श्वः','ह्यः','च','अपि','एव','पुनः','कुत्र','कदा','सदा']}
p=Path(__file__).parent
(p/'basics.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf8')
(p/'basics.js').write_text('window.BASICS_DATA = '+json.dumps(data,ensure_ascii=False,indent=2)+';\n',encoding='utf8')
print(len(nouns),'nominal bases;',len(verbs),'verbal roots')
