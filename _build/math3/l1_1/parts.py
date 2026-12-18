# -*- coding: utf-8 -*-
# محتوى الدرس ١-١ «الأنماط العددية» (رياضيات الصف الثالث، الفصل الأول)
LID = "math3l1_1"          # معرّف الدرس في المنصة (يبدأ بـ math3 ليُعرف أنه رياضيات ثالث)
PFX = "m3l11"              # بادئة التخزين المحلي
NKEY = "math3_l1_1"        # مفتاح أسئلة الدرس في nafes-math3.js
FILE = "math3-1-1-book.html"
TITLE = "الأنماط العددية"
NUM = "١-١"
TOPTITLE = "١-١ الأنماط العددية"
RUNHEAD = "الفصل الأول · الدرس ١-١: الجبر: الأنماط العددية"
CANVAS = "الرياضيات · الصف الثالث · الدرس ١-١"
RESULTS_LEAVE = ('<h3 style="margin:0 0 6px">قبل أن تغادر</h3>\n'
  '    <p>اكتب في دفترك نمطًا عدديًا، واطلب من أحد أفراد أسرتك أن يكتشف قاعدته.</p>\n'
  '    <div class="row" style="margin-bottom:12px"><button class="btn primary" data-go="discover">راجع: أكتشف النمط</button><button class="btn ghost" id="resetAll">ابدأ الدرس من جديد</button></div>')

VOCAB = 'const VOCAB=[["النَّمَط","هو سلسلة من الأعداد أو الأشكال التي تتبع قاعدة معيّنة. مثل: ١٥، ٢٥، ٣٥، ٤٥ (نضيف ١٠ في كل مرة)."]];'

LABELS = ('const LABELS={"f-ready":"أستعد: لوحات السرعة","f-hund":"لوحة المئة: أكمل القفزات","f-rule":"لعبة: النمط وقاعدته",'
  '"f-check":"لعبة: أكمل النمط (أتأكد)","f-fill":"لعبة: صيّاد الأعداد المفقودة","f-sort":"لعبة: نضيف أم نطرح؟",'
  '"f-life":"مسائل من واقع الحياة","f-grid":"الحس العددي: لوحة المئة","f-think":"أتحدّث وأكتب"};')

OBJS = r'''const OBJS=[
  {t:"أكتشف قاعدة النمط العددي (نضيف أو نطرح، وكم؟)",pages:[["discover","أكتشف النمط"],["ready","لوحة المئة"]],ar:[["jumps","قفزات النمط"]],
   concept:"<b>النمط</b> سلسلة من الأعداد أو الأشكال تتبع قاعدة معيّنة. لأكتشف القاعدة أقارن كل عدد بالذي بعده: هل الأعداد تكبر (<b>نضيف</b>) أم تصغر (<b>نطرح</b>)؟ وكم؟ مثل: ١٥، ٢٥، ٣٥، ٤٥ ← نضيف ١٠ في كل مرة.",
   enrich:"مسألة مفتوحة (ص١٥): أكتب نمطًا عدديًا، ثم أوضّحه.",
   rq:[{q:"قاعدة النمط ٥، ١٠، ١٥، ٢٠:",o:["نضيف ٥","نضيف ١٠","نطرح ٥","نضيف ٢"],a:0},{q:"قاعدة النمط ١٥٠، ١٤٥، ١٤٠:",o:["نطرح ٥","نضيف ٥","نطرح ١٠","نطرح ٤"],a:0},{q:"قاعدة النمط ٣٤، ٣٦، ٣٨:",o:["نضيف ٢","نضيف ٣","نطرح ٢","نضيف ١"],a:0}]},
  {t:"أوسّع النمط، وأجد العدد التالي والعدد المفقود",pages:[["missing","العدد المفقود"],["discover","أكمل النمط"]],ar:[["jumps","قفزات النمط"]],
   concept:"بعد أن أعرف القاعدة أطبّقها: <b>للعدد التالي</b> أطبّقها على آخر عدد، و<b>للعدد المفقود</b> أطبّقها على العدد الذي قبله، ثم أتحقق بالعدد الذي بعده. مثل: ١٥٠، ١٤٥، ١٤٠، ▢، ١٣٠ ← نطرح ٥ ← ١٣٥.",
   enrich:"الحس العددي (ص١٥): أكمل قطعة لوحة المئة التي تبدأ بالعدد ٤٤ وتنتهي بالعدد ٦٦.",
   rq:[{q:"العدد المناسب: ٥، ١٠، ١٥، ٢٠، ▢، ٣٠",o:["٢٥","٢١","٢٢","٣٥"],a:0},{q:"العدد المفقود: ٢٨، ٢٤، ٢٠، ▢، ١٢، ٨",o:["١٦","١٨","١٤","١٥"],a:0},{q:"العددان المفقودان: ١٠٥، ١٠٠، ▢، ٩٠، ▢، ٨٠",o:["٩٥، ٨٥","٩٥، ٩٠","٩٨، ٨٨","٩٠، ٨٥"],a:0}]},
  {t:"أحلّ مسائل من واقع الحياة على الأنماط العددية",pages:[["life","من واقع الحياة"]],ar:[],
   concept:"في المسألة أكتب الأعداد بالترتيب (يومًا بعد يوم، أو مرة بعد مرة)، ثم أكتشف القاعدة وأكمل حتى أصل إلى المطلوب. مثل: ليلى تقرأ ٣، ٦، ٩، ١٢، ١٥ صفحة ← نضيف ٣ ← يوم الخميس ١٨ صفحة.",
   enrich:"أتحدّث (ص١٤): بدأت العدّ القفزي من ٢٠ حتى وصلت إلى ٣٦، هل يمكن أن يكون النمط هو العدّ القفزي ثلاثات؟ أوضّح إجابتي.",
   rq:[{q:"ركض ناصر ٤ دورات ثم ٦ ثم ٨. كم دورة في اليوم الخامس؟",o:["١٢","١٠","١٤","١٦"],a:0},{q:"رسمت هند ٦ نجمات ثم ١٠ ثم ١٤. كم نجمة في الصفحة الرابعة؟",o:["١٨","١٦","٢٠","٢٢"],a:0},{q:"يوفّر أحمد ٤، ٨، ١٢، ١٦ ريالًا. كم ريالًا يوفّر في اليوم العاشر؟",o:["٤٠","٢٠","٣٦","٤٤"],a:0}]}
];
const POSTMAP=[0,0,0,1,1,1,1,2,2,2];
const FORMMAP={"f-ready":0,"f-rule":0,"f-sort":0,"f-hund":1,"f-check":1,"f-fill":1,"f-grid":1,"f-life":2,"f-think":2};
'''

NREM = r'''const NREM=[
  {tip:"<b>المعرفة</b>: أتذكّر أن النمط يتبع قاعدة واحدة. أقارن كل عدد بالذي بعده لأعرف: نضيف أم نطرح؟ وكم؟ ثم أطبّق القاعدة لأجد العدد المفقود.",pages:[["discover","أكتشف النمط"],["missing","العدد المفقود"]],
   rq:[{q:"العدد المفقود: ٣٤، ٣٦، ▢، ٤٠",o:["٣٨","٣٧","٣٩","٤٢"],a:0},{q:"العدد المفقود: ١٠٥، ١٠٠، ▢، ٩٠",o:["٩٥","٩٠","٩٨","٨٥"],a:0}]},
  {tip:"<b>التطبيق</b>: أكتب أعداد المسألة بالترتيب كما في جدول ليلى، وأكتشف القاعدة، ثم أكمل النمط حتى أصل إلى المطلوب.",pages:[["life","من واقع الحياة"]],
   rq:[{q:"ركض ناصر ٤ دورات ثم ٦ ثم ٨. كم دورة في اليوم الخامس؟",o:["١٢","١٠","٩","١٤"],a:0},{q:"يوفّر أحمد ٤، ٨، ١٢، ١٦ ريالًا. كم يوفّر في اليوم الخامس؟",o:["٢٠","١٨","٢٤","١٧"],a:0}]},
  {tip:"<b>الاستدلال</b>: أتأكد أن القاعدة نفسها بين كل عددين، وأتحقق من إجابتي بإكمال النمط إلى آخره قبل أن أختار.",pages:[["think","أتحدّى"],["ready","لوحة المئة"]],
   rq:[{q:"بدأت العدّ القفزي من ٢٠ حتى ٣٦. هل يمكن أن يكون العدّ بالثلاثات؟",o:["لا؛ لأن العدّ بالثلاثات من ٢٠ لا يمرّ بالعدد ٣٦","نعم؛ لأن ٣٦ أكبر من ٢٠"],a:0},{q:"في لوحة المئة: العدد الذي تحت ٥٧ مباشرة هو:",o:["٦٧","٥٨","٤٧","٥٦"],a:0}]}
];
'''

NAFES = r'''/* ---------- NAFES: أسئلة هذا الدرس من nafes-math3.js (كما وردت في البنك) ---------- */
const LVT=["معرفة","تطبيق","استدلال"];
const ND3=(window.NAFES_DATA||{})["__NKEY__"]||{DOM:["رياضيات"],SUB:[],STDS:[],Q:[]};
/* المجالات الفرعية: ما يخص هذا الدرس فقط */
const NF_SUBI=[];ND3.STDS.forEach(S=>{if(NF_SUBI.indexOf(S.sub)<0)NF_SUBI.push(S.sub)});
const NF_DOM=ND3.DOM;
const NF_SUB=NF_SUBI.map(i=>ND3.SUB[i]);
const NF_STDS=ND3.STDS.map(S=>({code:S.code,dom:S.dom||0,sub:NF_SUBI.indexOf(S.sub),t:S.t}));
const CODE=c=>'<span dir="ltr" class="nf-code">'+c+'</span>';
const nq=x=>{const S=NF_STDS[x.std];return '<div class="nf-meta"><span><b>المجال الرئيسي:</b> '+NF_DOM[S.dom]+'</span><span><b>المجال الفرعي:</b> '+NF_SUB[S.sub]+'</span><span><b>المعيار:</b> '+CODE(S.code)+' '+S.t+'</span><span><b>المستوى الإدراكي:</b> <span class="nlv l'+x.lv+'">'+LVT[x.lv]+'</span></span></div>'+x.q};
const NAFES_Q=ND3.Q.map(x=>({lv:x.lv,std:x.std,q:x.q,o:x.o,a:x.a}));
const PRE_IDX=NAFES_Q.map((_,i)=>i);
'''

SCENES = r'''const SCENES={
jumps(g,H){const {V,M,mesh,seg,ease,lerp,back}=H;
  g.add(mesh(new THREE.CylinderGeometry(3.2,3.2,.2,48),M(0xe9eef3,{roughness:.9}),0,.1,0));
  const vals=[15,25,35,45,55],cols=[0x2f7fc1,0x3aa35a,0xe0902a,0x9b4fc4,0xd84a4a],k=.055,towers=[],X=i=>2.4-i*1.2;
  vals.forEach((v,i)=>{const T=new THREE.Group();T.position.set(X(i),.2,0);g.add(T);
    const tens=Math.floor(v/10),ones=v%10;
    for(let j=0;j<tens;j++){const b=mesh(new THREE.BoxGeometry(.5,10*k-.02,.5),M(cols[i],{roughness:.5}),0,(j+.5)*10*k,0);T.add(b)}
    for(let j=0;j<ones;j++){const b=mesh(new THREE.BoxGeometry(.5,k-.008,.5),M(0xf3d34a,{roughness:.5}),0,tens*10*k+(j+.5)*k,0);T.add(b)}
    T.scale.set(1,.001,1);towers.push({T:T,h:v*k})});
  const ball=mesh(new THREE.SphereGeometry(.16,18,14),M(0xff5a5a,{emissive:0xd03030,emissiveIntensity:.4}));g.add(ball);
  const q=mesh(new THREE.BoxGeometry(.5,.5,.5),new THREE.MeshStandardMaterial({color:0x9aa4ad,transparent:true,opacity:.35}),X(4),.45,0);g.add(q);
  return {title:"قفزات النمط: نضيف ١٠",dur:17,
    steps:[[0,"نبدأ بالعدد ١٥: عشرة واحدة وخمسة آحاد"],[3,"نضيف ١٠ ← ٢٥"],[5.5,"نضيف ١٠ ← ٣٥"],[8,"نضيف ١٠ ← ٤٥"],[10.5,"كل برج يزيد على الذي قبله عشرة واحدة: القاعدة نضيف ١٠"],[13,"نوسّع النمط: ٤٥ + ١٠ = ٥٥"]],
    labels:vals.map((v,i)=>({pos:V(X(i),.35+v*k+.35,0),show:x=>x>=(i===0?.8:i===4?13:3+(i-1)*2.5),text:ar(v)})).concat([{pos:V(X(4),1.1,0),show:x=>x>=10.5&&x<13,text:"؟"}]),
    update(x,rt){const t0=[0,3,5.5,8,13];
      towers.forEach((o,i)=>{o.T.scale.y=Math.max(.001,back(seg(x,t0[i],t0[i]+1.2)))});
      q.visible=x>=10.5&&x<13.4;q.material.opacity=.25+.15*Math.sin(rt*4);
      const j=x<3?-1:x<5.5?0:x<8?1:x<10.5?2:x>=13?3:-1,ts=[3,5.5,8,10.5,13][j+1]||0;
      if(j<0){ball.visible=x<3;ball.position.set(X(0),.35+15*k+.2+Math.abs(Math.sin(rt*3))*.25,0)}
      else{ball.visible=true;const u=ease(seg(x,j===3?13:[3,5.5,8][j],(j===3?13:[3,5.5,8][j])+1.2)),a=towers[j],b=towers[j+1];
        ball.position.set(lerp(X(j),X(j+1),u),lerp(.35+a.h,.35+b.h*Math.min(1,u*1.2),u)+.2+Math.sin(u*Math.PI)*1.1,0)}}};
}
};
'''

PAGES_EXTRA_CSS = r'''<style>
/* رياضيات الثالث */
.seq{display:inline-block;white-space:nowrap;font-weight:700;letter-spacing:.3px}
.bx{display:inline-block;width:1.5em;height:1.15em;border-radius:5px;background:#d9dde3;vertical-align:middle;margin:0 2px}
.tb3{border-collapse:collapse;min-width:200px;font-size:18px;margin:6px 0;background:#fff;box-shadow:0 2px 8px rgba(0,0,0,.08);border-radius:12px;overflow:hidden}
.tb3 caption{font-weight:700;color:#7a3db8;padding:4px 0}.tb3 th{background:#2f5f9a;color:#fff;padding:6px 14px}.tb3 td{border:1px solid #dfe5ea;padding:5px 14px;text-align:center}.tb3 tr:nth-child(even) td{background:#fdf3e4}
.fa-top{display:flex;justify-content:space-between;align-items:center;gap:8px;margin:0 0 8px;font-size:15px;color:#4a5a66}
.fa-stars{letter-spacing:2px;font-size:18px}
.fa-board{background:#f4f9ff;border:2px dashed #9cc4e8;border-radius:16px;padding:14px 8px;margin:0 0 10px;overflow-x:auto}
.fa-seq{display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:4px;font-size:26px;font-weight:800;color:#22323d}
.fa-seq .cm{color:#8a97a3;margin:0 2px}
.fa-slot{min-width:58px;height:48px;border-radius:12px;border:3px dashed #7a8a97;background:#fff;font:inherit;font-size:24px;font-weight:800;color:#1d5f86;cursor:pointer;padding:0 6px}
.fa-slot.on{border-color:#e0902a;background:#fff4e6;box-shadow:0 0 0 4px #ffe1b8}
.fa-slot.filled{border-style:solid}.fa-slot.ok{border-color:#2e9a4a;background:#e9f8ec;color:#1f7a37}.fa-slot.bad{border-color:#d0453a;background:#fdeceb;color:#b3261e}
.fa-chips{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin:0 0 10px}
.fa-chips .chip{min-width:62px;font-size:22px;font-weight:800;padding:8px 12px}
.fa-grid{border-collapse:collapse;margin:0 auto}.fa-grid td{border:2px solid #33475b;width:64px;height:54px;text-align:center;font-size:22px;background:#fff;padding:2px}
.fa-grid td.no{border:none;background:transparent}.fa-grid .fa-slot{min-width:52px;height:44px;font-size:20px}
.fa-end{text-align:center}.fa-end .fa-stars{font-size:30px;display:block;margin:6px 0}
.h100{display:grid;grid-template-columns:repeat(10,1fr);gap:3px;max-width:520px;margin:8px auto;direction:rtl}
.hc{aspect-ratio:1;border:1px solid #c9d3db;border-radius:6px;background:#fff;font:inherit;font-size:15px;font-weight:700;color:#22323d;cursor:pointer;padding:0}
.hc.hl{background:#fff0a8;border-color:#e6c84a}.hc.hit{background:#7cc77a;border-color:#3e9a3e;color:#fff}.hc.miss{background:#f6b8b2;border-color:#d0453a}
.h-modes .btn{font-size:14.5px}
@media (max-width:520px){.hc{font-size:12.5px}.fa-seq{font-size:21px}.fa-slot{min-width:48px;height:42px;font-size:20px}.fa-grid td{width:52px;height:46px;font-size:19px}}
</style>
'''

# التسجيل في المنصة
SHELF = '{f:"%s",t:"%s",k:"الرياضيات · الصف الثالث · الدرس %s",bg:"#1d4f7a",ic:"math",tags:["ألعاب ممتعة","تدريب «نافس»"]}' % (FILE, TITLE, NUM)
TEACH_OBJ = ["اكتشاف قاعدة النمط", "توسيع النمط والعدد المفقود", "مسائل من واقع الحياة"]
TEACH_STDS = [["٣-٤-٢-١-١", "الأنماط"]]
