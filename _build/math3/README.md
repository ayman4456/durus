# بناء كتب رياضيات الصف الثالث (مِجهر)

كل درس في مجلد (`l1_1` …) فيه: `parts.py` (المعرّفات والأهداف والتشخيص والمشهد المجسّم)، و`pages.html` (الصفحات)،
و`helpers.js` (الرسوم والألعاب)، و`main.js` (الأسئلة والأنشطة).

```
python3 _build/math3/build.py l1_1      # ينسخ محرك foodchain-book.html ويستبدل المحتوى → math3-1-1-book.html
python3 _build/math3/register.py l1_1   # يسجّل الكتاب في index.html و teacher.html و mijhar-data.js و nafes-math3.js
```
أسئلة «نافس» لا تُنسخ في الكتاب: يقرؤها الكتاب من `nafes-math3.js` بمفتاح درسه (`math3_l1_1` …).
