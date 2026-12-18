/* ---------- رياضيات الثالث: أدوات الرسم والألعاب ---------- */
/* الأعداد والتعبيرات تُكتب بترتيب القراءة من اليمين إلى اليسار (كما في الكتاب وبنك «نافس») */
const SQ=a=>'<span class="seq">'+a.map(v=>v==null?'<i class="bx"></i>':ar(v)).join("، ")+'</span>';
const KUFI='font-family="Noto Kufi Arabic,Tahoma,sans-serif"';
/* أعداد من اليمين إلى اليسار مع أقواس القفزات تحتها */
function arcsSvg(nums,lab,o){o=o||{};const n=nums.length,W=o.w||400,step=(W-50)/(n-1),y=o.y||44;let s='';
  const X=i=>W-25-i*step;
  nums.forEach((v,i)=>{const x=X(i),hide=o.hide&&o.hide.indexOf(i)>=0;
    s+=hide?'<rect x="'+(x-20)+'" y="'+(y-22)+'" width="40" height="34" rx="6" fill="#d9dde3"/>':'<text x="'+x+'" y="'+(y+4)+'" font-size="26" font-weight="700" text-anchor="middle" fill="'+((o.hl&&o.hl.indexOf(i)>=0)?"#c0392b":"#22323d")+'" '+KUFI+'>'+ar(v)+'</text>';
    if(i<n-1&&(o.upto==null||i<o.upto)){const x2=X(i+1),m=(x+x2)/2;
      s+='<path d="M'+(x-8)+' '+(y+18)+' Q'+m+' '+(y+52)+' '+(x2+8)+' '+(y+18)+'" fill="none" stroke="#2f7fc1" stroke-width="2.4"/><path d="M'+(x2+8)+' '+(y+18)+' l9 2 l-5 7z" fill="#2f7fc1"/>'+
        '<text x="'+m+'" y="'+(y+52)+'" font-size="17" font-weight="700" text-anchor="middle" fill="#2f7fc1" '+KUFI+'>'+lab+'</text>'}});
  return s}
function signsSvg(){let s='';[40,60,80,100].forEach((v,i)=>{const x=315-i*90;
  s+='<circle cx="'+x+'" cy="62" r="40" fill="#fff" stroke="#d62d2d" stroke-width="9"/><text x="'+x+'" y="72" font-size="'+(v>99?27:31)+'" font-weight="800" text-anchor="middle" fill="#1b1b1b" font-family="Tahoma,sans-serif">'+ar(v)+'</text>'});return s}
(function(){
  let c='<rect width="800" height="300" fill="#eaf4fb"/><rect y="236" width="800" height="64" fill="#7a8794"/><rect y="264" width="800" height="6" fill="#f3d34a"/>';
  [40,60,80,100].forEach((v,i)=>{const x=650-i*165;
    c+='<rect x="'+(x-5)+'" y="200" width="10" height="40" fill="#9aa4ad"/><circle cx="'+x+'" cy="150" r="54" fill="#fff" stroke="#d62d2d" stroke-width="12"/><text x="'+x+'" y="164" font-size="'+(v>99?38:44)+'" font-weight="800" text-anchor="middle" fill="#1b1b1b" font-family="Tahoma,sans-serif">'+ar(v)+'</text>';
    if(i<3){const x2=x-165,m=(x+x2)/2;c+='<path d="M'+(x-34)+' 92 Q'+m+' 46 '+(x2+34)+' 92" fill="none" stroke="#2f7fc1" stroke-width="5"/><text x="'+m+'" y="64" font-size="26" font-weight="700" text-anchor="middle" fill="#2f7fc1" '+KUFI+'>+'+ar(20)+'</text>'}});
  $("#coverArt").innerHTML=c;
  $("#signsSvg").innerHTML=signsSvg();
  $("#ex3Svg").innerHTML=arcsSvg([150,145,140,135,130,125],"−"+ar(5),{hl:[3,5]});
  $("#ex2Svg").innerHTML=arcsSvg([3,6,9,12,15,18],"+"+ar(3),{hide:[5]});
  $("#layBtn").addEventListener("click",()=>{$("#ex2Svg").innerHTML=arcsSvg([3,6,9,12,15,18],"+"+ar(3),{hl:[5]});const b=$("#layBx");b.outerHTML='<b style="color:#c0392b">١٨</b>';$("#layBtn").outerHTML='<p class="simple" style="margin:8px 0 0">إذن عدد الصفحات التي ستقرؤها يوم الخميس <b>١٨ صفحة</b>.</p>'});
})();

/* ---------- لعبة: أكمل النمط / قطعة من لوحة المئة ---------- */
function fillAct(el,cfg){
  const R=cfg.rounds;let r=0,first=[],vals={},sel=null,checked=false;
  const blanks=rd=>{const b=[];if(rd.s)rd.h.forEach(i=>b.push({k:"s"+i,v:rd.s[i]}));else rd.g.forEach((row,ri)=>row.forEach((v,ci)=>{if(v!=null&&rd.giv.indexOf(v)<0)b.push({k:ri+"_"+ci,v:v})}));return b};
  const ruleOf=rd=>{if(!rd.s)return "";const d=rd.s[1]-rd.s[0];return d>0?"نضيف "+ar(d):"نطرح "+ar(-d)};
  function chips(rd){const B=blanks(rd),ans=B.map(b=>b.v),d=rd.s?Math.abs(rd.s[1]-rd.s[0]):1,set=[];
    ans.forEach(a=>{if(set.indexOf(a)<0)set.push(a)});
    const ex=[];ans.forEach(a=>[a+1,a-1,a+10,a-10,a+d+1].forEach(v=>{if(v>0&&set.indexOf(v)<0&&ex.indexOf(v)<0)ex.push(v)}));
    const k=Math.max(2,Math.min(4,6-set.length));let h=[...String(JSON.stringify(rd))].reduce((x,c)=>(x*31+c.charCodeAt(0))%9973,3);
    for(let i=0;i<k&&ex.length;i++){h=(h*17+7)%9973;set.push(ex.splice(h%ex.length,1)[0])}
    return set.sort((a,b)=>((a*37+h)%13)-((b*37+h)%13))}
  function slot(k){const v=vals[k];return '<button class="fa-slot'+(v!=null?" filled":"")+(sel===k?" on":"")+'" data-k="'+k+'" aria-label="خانة فارغة">'+(v!=null?ar(v):"")+'</button>'}
  function board(rd){
    if(rd.s)return '<div class="fa-seq">'+rd.s.map((v,i)=>rd.h.indexOf(i)>=0?slot("s"+i):'<b>'+ar(v)+'</b>').join('<span class="cm">،</span>')+'</div>';
    return '<table class="fa-grid">'+rd.g.map((row,ri)=>'<tr>'+row.map((v,ci)=>v==null?'<td class="no"></td>':'<td>'+(rd.giv.indexOf(v)>=0?'<b>'+ar(v)+'</b>':slot(ri+"_"+ci))+'</td>').join("")+'</tr>').join("")+'</table>'}
  function draw(){
    if(r>=R.length){const got=first.filter(Boolean).length;
      el.innerHTML='<div class="fa-end"><div class="fa-stars">'+first.map(f=>f?"⭐":"☆").join("")+'</div><p><b>'+ar(got)+' / '+ar(R.length)+'</b> جولات صحيحة من أول محاولة. '+praise(Math.round(got/R.length*100))+'</p><button class="btn ghost" data-f="again">العب مرة أخرى</button></div>';return}
    const rd=R[r],B=blanks(rd);if(sel===null||vals[sel]!=null){const e=B.find(b=>vals[b.k]==null);sel=e?e.k:null}
    el.innerHTML='<div class="fa-top"><span class="fa-n">'+(rd.t?rd.t+' · ':'')+'جولة '+ar(r+1)+' من '+ar(R.length)+'</span><span class="fa-stars">'+first.map(f=>f?"⭐":"☆").join("")+'</span></div>'+
      '<div class="fa-board">'+board(rd)+'</div><div class="fa-chips">'+chips(rd).map(v=>'<button class="chip" data-v="'+v+'">'+ar(v)+'</button>').join("")+'</div>'+
      '<div class="row"><button class="btn primary" data-f="check">تحقق</button><button class="btn" data-f="next" hidden>'+(r===R.length-1?"النتيجة":"الجولة التالية")+' ◀</button></div><div class="msg"></div>'}
  el.addEventListener("click",e=>{
    const f=e.target.closest("[data-f]"),s=e.target.closest(".fa-slot"),c=e.target.closest(".chip[data-v]");
    if(f&&f.dataset.f==="again"){r=0;first=[];vals={};sel=null;checked=false;draw();return}
    if(f&&f.dataset.f==="next"){r++;vals={};sel=null;checked=false;draw();return}
    const rd=R[r];if(!rd)return;const B=blanks(rd);
    if(s){sel=s.dataset.k;$$(".fa-slot",el).forEach(x=>x.classList.toggle("on",x===s));return}
    if(c){if(sel===null)return;vals[sel]=+c.dataset.v;const sl=$('.fa-slot[data-k="'+sel+'"]',el);sl.textContent=ar(vals[sel]);sl.classList.add("filled");sl.classList.remove("ok","bad");
      const nx=B.find(b=>vals[b.k]==null);sel=nx?nx.k:sel;$$(".fa-slot",el).forEach(x=>x.classList.toggle("on",x.dataset.k===sel));$(".msg",el).textContent="";return}
    if(f&&f.dataset.f==="check"){const m=$(".msg",el);
      if(B.some(b=>vals[b.k]==null)){m.className="msg bad";m.textContent="املأ كل المربعات أولًا.";return}
      let ok=0;B.forEach(b=>{const g=vals[b.k]===b.v,x=$('.fa-slot[data-k="'+b.k+'"]',el);x.classList.toggle("ok",g);x.classList.toggle("bad",!g);x.classList.remove("on");if(g)ok++});
      const all=ok===B.length;if(!checked){checked=true;first[r]=all}
      if(all){m.className="msg ok";m.innerHTML="أحسنت! 🌟"+(rd.s?" القاعدة: <b>"+ruleOf(rd)+"</b> في كل مرة.":"");$$(".fa-slot",el).forEach(x=>x.disabled=true);$(".chip",el)&&$$(".chip",el).forEach(x=>x.disabled=true);f.hidden=true;$('[data-f="next"]',el).hidden=false;
        if(r===R.length-1&&cfg.key)saveScore(cfg.key,first.filter(Boolean).length,R.length,first.slice())}
      else{m.className="msg bad";m.textContent="صحيح "+ar(ok)+" من "+ar(B.length)+". "+(rd.s?"قارن كل عدد بالذي قبله، ثم":"تذكّر: يسارًا نضيف ١، وأسفل نضيف ١٠. ثم")+" غيّر المربع الأحمر.";
        B.forEach(b=>{if(vals[b.k]!==b.v){delete vals[b.k]}});const nx=B.find(b=>vals[b.k]==null);sel=nx?nx.k:null;$$(".fa-slot",el).forEach(x=>x.classList.toggle("on",x.dataset.k===sel))}}
  });
  draw();
}

/* ---------- لوحة المئة: أنماط + لعبة أكمل القفزات ---------- */
function hundAct(el,cfg){
  const MODES=[{id:"two",t:"نضيف ٢ (كما في كتابي)",f:n=>n%2===0},{id:"five",t:"نضيف ٥",f:n=>n%5===0},{id:"ten",t:"نضيف ١٠ من ٥",f:n=>n%10===5}];
  let mode="two",game=null;
  const G=cfg.game,tg=G.next.slice();
  function cells(){let h='<div class="h100">';for(let i=1;i<=100;i++){let c="";
    if(game){if(G.show.indexOf(i)>=0)c="hl";else if(game.hit.indexOf(i)>=0)c="hit";}
    else{const M=MODES.find(m=>m.id===mode);if(M&&M.f(i))c="hl"}
    h+='<button class="hc '+c+'" data-n="'+i+'">'+ar(i)+'</button>'}return h+'</div>'}
  function draw(){
    el.innerHTML=(game?'<div class="simple" style="margin:0 0 8px">'+G.t+' '+SQ(G.show)+'<br>اضغط الأعداد '+ar(tg.length)+' التالية في النمط بالترتيب. <b id="hLeft"></b></div>':
      '<div class="row h-modes">'+MODES.map(m=>'<button class="btn'+(m.id===mode?" primary":"")+'" data-m="'+m.id+'">'+m.t+'</button>').join("")+'</div>')+cells()+
      '<div class="row">'+(game?'<button class="btn ghost" data-h="back">رجوع إلى الأنماط</button>':'<button class="btn primary" data-h="play">🎮 العب: أكمل القفزات</button>')+'</div><div class="msg"></div>';
    if(game)$("#hLeft",el).textContent="بقي "+ar(tg.length-game.hit.length)}
  el.addEventListener("click",e=>{
    const m=e.target.closest("[data-m]"),h=e.target.closest("[data-h]"),c=e.target.closest(".hc");
    if(m){mode=m.dataset.m;draw();return}
    if(h){game=h.dataset.h==="play"?{hit:[],bad:0,done:false}:null;draw();return}
    if(c&&game&&!game.done){const n=+c.dataset.n,need=tg[game.hit.length],msg=$(".msg",el);
      if(n===need){game.hit.push(n);c.classList.add("hit");$("#hLeft",el).textContent="بقي "+ar(tg.length-game.hit.length);msg.className="msg ok";msg.textContent="صحيح! "+G.rule;
        if(game.hit.length===tg.length){game.done=true;const got=Math.max(0,tg.length-game.bad);msg.innerHTML="أحسنت! أكملت النمط حتى "+ar(n)+" 🎉";if(cfg.key)saveScore(cfg.key,got,tg.length)}}
      else if(game.hit.indexOf(n)<0&&G.show.indexOf(n)<0){game.bad++;c.classList.add("miss");setTimeout(()=>c.classList.remove("miss"),600);msg.className="msg bad";msg.textContent="ليس هذا. "+G.hint}}
  });
  draw();
}
