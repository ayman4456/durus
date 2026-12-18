# -*- coding: utf-8 -*-
"""تسجيل كتاب رياضيات ثالث في index.html و teacher.html و mijhar-data.js و nafes-math3.js (آمن للتكرار)."""
import sys, os, importlib.util, json
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")); HERE = os.path.dirname(os.path.abspath(__file__)); L = sys.argv[1]
spec = importlib.util.spec_from_file_location("parts", os.path.join(HERE, L, "parts.py"))
P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P)
def edit(f, fn):
    p = os.path.join(REPO, f); s = open(p, encoding="utf-8").read(); n = fn(s)
    if n != s: open(p, "w", encoding="utf-8").write(n); print("updated", f)
    else: print("unchanged", f)
def rep1(s, a, b):
    assert s.count(a) == 1, (f"anchor x{s.count(a)}", a[:70]); return s.replace(a, b)

def idx(s):
    if 'file:"%s"' % P.FILE in s: return s
    # رف كتب رياضيات الثالث
    if "const M3=[" not in s:
        s = rep1(s, "const M6=[", "const M3=[];\nconst M6=[")
        s = rep1(s, '$("#shelf3").innerHTML=B3.concat(L3).map(book)', '$("#shelf3").innerHTML=B3.concat(M3,L3).map(book)')
        s = rep1(s, 'TG==="3"?(TSUBJ==="sci"?B3:TSUBJ==="lang"?L3:[])', 'TG==="3"?(TSUBJ==="sci"?B3:TSUBJ==="lang"?L3:TSUBJ==="math"?M3:[])')
    i = s.index("const M3=["); j = s.index("];", i)
    s = s[:j] + ("," if s[j-1] != "[" else "") + P.SHELF + s[j:]
    s = rep1(s, '{id:"lang3l8",file:"lang3-satellites-book.html",pfx:"l3l8",t:"الأقمار الصناعية"}]',
             '{id:"lang3l8",file:"lang3-satellites-book.html",pfx:"l3l8",t:"الأقمار الصناعية"}]'.replace("}]", "}") + ',{id:"%s",file:"%s",pfx:"%s",t:"%s"}]' % (P.LID, P.FILE, P.PFX, P.TITLE)) \
        if '{id:"lang3l8",file:"lang3-satellites-book.html",pfx:"l3l8",t:"الأقمار الصناعية"}]' in s else \
        s.replace("}];\nlet STU=", ',{id:"%s",file:"%s",pfx:"%s",t:"%s"}];\nlet STU=' % (P.LID, P.FILE, P.PFX, P.TITLE), 1)
    s = rep1(s, "|path):/.test(k)", "|%s|path):/.test(k)" % P.PFX)
    return s
edit("index.html", idx)

def tch(s):
    if '%s:{' % P.LID in s: return s
    a = '  sci3l1:{file:"sci3-living-book.html"'
    line = '  %s:{file:"%s",title:"%s %s (رياضيات ثالث)",obj:%s,nafes:true,stds:%s},\n' % (P.LID, P.FILE, P.NUM, P.TITLE, json.dumps(P.TEACH_OBJ, ensure_ascii=False), json.dumps(P.TEACH_STDS, ensure_ascii=False))
    return rep1(s, a, line + a)
edit("teacher.html", tch)

def mj(s):
    if '"%s"' % P.LID in s: return s
    i = s.index("const ORDER=["); j = s.index("];", i)
    return s[:j] + ',"%s"' % P.LID + s[j:]
edit("mijhar-data.js", mj)

def nf(s):
    if "const BOOKS3=" not in s:
        s = rep1(s, "/* أسئلة الفصل الثاني: تبقى بطاقات معايير حتى يصل فهرسه */",
            "/* الكتب التفاعلية: كل كتاب يقرأ أسئلة درسه بمعرّف الكتاب (للتقارير والإحصاءات) */\nconst BOOKS3={};\nObject.keys(BOOKS3).forEach(b=>{const d=D[\"math3_l\"+BOOKS3[b]];if(d)D[b]=Object.assign({},d,{title:d.title.replace(/^\\S+\\s/,\"\")})});\n/* أسئلة الفصل الثاني: تبقى بطاقات معايير حتى يصل فهرسه */")
    if '"%s":' % P.LID in s: return s
    key = P.NKEY.replace("math3_l", "")
    return rep1(s, "const BOOKS3={", 'const BOOKS3={"%s":"%s",' % (P.LID, key)).replace(',};', '};')
edit("nafes-math3.js", nf)
