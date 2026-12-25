/* «مِجهر» — ترويسة المدرسة لأوراق العمل: تُقرأ من إعدادات المعلم (mijhar:school) */
(function(){
let SET={};try{SET=JSON.parse(localStorage.getItem("mijhar:school"))||{}}catch(e){}
const esc=s=>String(s||"").replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
document.querySelectorAll("[data-moe]").forEach(e=>e.innerHTML=SET.logo?'<img src="'+SET.logo+'" alt="وزارة التعليم">':'<b>وزارة التعليم</b><small>Ministry of Education</small>');
document.querySelectorAll("[data-school]").forEach(e=>e.innerHTML=esc(SET.dir||"الإدارة العامة للتعليم بمنطقة مكة المكرمة")+(SET.off?'<br>'+esc(SET.off):"")+'<br>'+esc(SET.sch||"مدرسة ……………………")+(SET.sch2?'<br>'+esc(SET.sch2):""));
document.querySelectorAll("[data-year]").forEach(e=>e.textContent=(SET.year||"١٤٤٨هـ")+(SET.term?" · "+SET.term:""));
const kp=document.getElementById("keyPage"),kc=document.getElementById("showKey");if(kp&&kc)kc.onchange=()=>{kp.style.display=kc.checked?"":"none"};
})();
