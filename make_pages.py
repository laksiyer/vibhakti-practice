"""Regenerate case-specific HTML shells from the home page (no dependencies)."""
from pathlib import Path
root=Path(__file__).resolve().parent
base=(root/'index.html').read_text(encoding='utf-8')
for filename,scope,title in [('dvitiya.html','2','द्वितीया विभक्तिः'),('shashthi.html','6','षष्ठी विभक्तिः'),('saptami.html','7','सप्तमी विभक्तिः'),('mixed.html','mix','मिश्राभ्यासः')]:
    text=base.replace('<body>','<body data-scope="'+scope+'">',1).replace('<title>विभक्ति-अभ्यासः | Sanskrit Practice</title>',f'<title>{title} | विभक्ति-अभ्यासः</title>',1)
    (root/filename).write_text(text,encoding='utf-8')
