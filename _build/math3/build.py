# -*- coding: utf-8 -*-
"""بناء كتاب تفاعلي لرياضيات الصف الثالث بنسخ محرك foodchain-book.html واستبدال مناطق المحتوى.
الاستعمال: python3 build.py l1_1   (يقرأ l1_1/parts.py و pages.html و helpers.js و main.js)"""
import sys, os, re, importlib.util
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
HERE = os.path.dirname(os.path.abspath(__file__))
L = sys.argv[1]
D = os.path.join(HERE, L)
spec = importlib.util.spec_from_file_location("parts", os.path.join(D, "parts.py"))
P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P)
rd = lambda f: open(f, encoding="utf-8").read()
s = rd(os.path.join(REPO, "foodchain-book.html"))
G3CSS = rd(os.path.join(REPO, "lang3-adel-book.html"))
a = G3CSS.index('<style>.home-btn{'); a = G3CSS.index('</style>', a) + 8; b = G3CSS.index('</head>', a)
G3CSS = G3CSS[a:b]  # تنسيقات الصف الثالث (كما في كتب لغتي ثالث)

def one(old, new):
    global s
    n = s.count(old); assert n == 1, (n, old[:80]); s = s.replace(old, new)
def span(start, end, new, keep_end=True):
    global s
    i = s.index(start); assert s.count(start) == 1, start[:60]
    j = s.index(end, i)
    s = s[:i] + new + (s[j:] if keep_end else s[j + len(end):])

# ١) العنوان والبادئة ومعرّف الدرس
one('<title>السلاسل والشبكات الغذائية وهرم الطاقة — كتاب تفاعلي</title>', '<title>%s — كتاب تفاعلي · رياضيات الصف الثالث</title>' % P.TITLE)
assert s.count('fc6:') == 8; s = s.replace('fc6:', P.PFX + ':')
assert s.count('foodchain6') == 2; s = s.replace('foodchain6', P.LID)
# ٢) التنسيقات
one('<style>.home-btn{display:inline-grid;place-items:center;text-decoration:none;color:inherit}</style></head>',
    '<style>.home-btn{display:inline-grid;place-items:center;text-decoration:none;color:inherit}</style>' + G3CSS + P.PAGES_EXTRA_CSS + '</head>')
one('<div class="top-title" id="topTitle">السلاسل والشبكات الغذائية</div>', '<div class="top-title" id="topTitle">%s</div>' % P.TOPTITLE)
# ٣) الصفحات
span('<!-- ============ COVER ============ -->', '<!-- ============ RESULTS ============ -->', rd(os.path.join(D, "pages.html")).replace("__LID__", P.LID))
span('<h3 style="margin:0 0 6px">أكمل مطويتك</h3>', '\n  </div>\n</section>', P.RESULTS_LEAVE)
# ٤) المحرك: حماية quiz من قائمة فارغة، وتحميل أسئلة نافس للصف الثالث
one('function quiz(el,qs,o){\n  o=o||{};', 'function quiz(el,qs,o){\n  if(!qs||!qs.length){el.innerHTML="";return}\n  o=o||{};')
one('<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>',
    '<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>\n<script src="nafes-math3.js?v=1218c"></script>')
# ٥) المحتوى البرمجي
span('const SV={bee:', '/* ---------- vocabulary ---------- */', rd(os.path.join(D, "helpers.js")) + "\n")
span('const VOCAB=[', '\n(function(){\n  $("#vocab")', P.VOCAB)
span('/* ---------- NAFES bank items', '/* ---------- pretest ---------- */', P.NAFES.replace("__NKEY__", P.NKEY) + "\n")
span('/* ---------- pretest ---------- */', '/* ---------- results ---------- */', rd(os.path.join(D, "main.js")) + "\n")
span('const LABELS={', '\n\nfunction renderResults(){', P.LABELS)
one("'<div class=\"runhead\"><span>العلوم · الصف السادس الابتدائي</span><span>الفصل الخامس · الدرس الأول: السلاسل والشبكات الغذائية</span></div>'",
    "'<div class=\"runhead\"><span>الرياضيات · الصف الثالث الابتدائي</span><span>%s</span></div>'" % P.RUNHEAD)
one('x.fillText("العلوم · الصف السادس · الدرس الثاني",W-120,212);', 'x.fillText("%s",W-120,212);' % P.CANVAS)
span('const SCENES={', '\nfunction caption(){', P.SCENES)
span('const OBJS=[', 'const esc=', P.OBJS)
span('const NREM=[', 'function nafesStats(){', P.NREM)
# ٦) تشخيص نافس: تجاهل المستويات التي لا أسئلة لها في الدرس
one('function renderNafes(){const d=$("#nafesDiag"),p=$("#nafesPlan");if(!d)return;',
    'function renderNafes(){const d=$("#nafesDiag"),p=$("#nafesPlan");if(!d)return;if(!NAFES_Q.length){d.innerHTML=\'<div class="sheet"><p>تعذّر تحميل أسئلة «نافس» لهذا الدرس. تحقق من الاتصال ثم أعد فتح الكتاب.</p></div>\';p.innerHTML=\'<div class="sheet"><p>—</p></div>\';return}')
one("'<h4 class=\"nf-h\">حسب المستوى الإدراكي</h4>'+[0,1,2].map(", "'<h4 class=\"nf-h\">حسب المستوى الإدراكي</h4>'+[0,1,2].filter(k=>st.post.lv[k]!=null).map(")
one('const weak=[0,1,2].filter(k=>st.post.lv[k]<80)', 'const weak=[0,1,2].filter(k=>st.post.lv[k]!=null&&st.post.lv[k]<80)')

# بقايا المحتوى القديم؟
for w in ["غذائ", "السلسلة", "المحلل", "foodchain", "fc6", "dolphin", "مطويت"]:
    assert w not in s, w
open(os.path.join(REPO, P.FILE), "w", encoding="utf-8").write(s)
print("built", P.FILE, len(s))
