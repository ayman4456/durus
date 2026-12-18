/* «مِجهر» — الصف الدراسي (الثالث / السادس)
   الصف يُعرف من رمز الدرس (أول رقم فيه: 3 → الثالث، وغير ذلك السادس)، ومن الفصل (٣/١ → الثالث).
   اختيار المعلم يُحفظ على الجهاز في durus:grade، ويمكن تمريره في الرابط ?g=3 */
(function(){
  var K="durus:grade",N={"3":"الثالث","6":"السادس"};
  function ofId(id){var m=String(id||"").match(/\d/);return m&&m[0]==="3"?"3":"6"}
  function ofCls(c){var s=String(c||"").replace(/[٠-٩]/g,function(d){return "٠١٢٣٤٥٦٧٨٩".indexOf(d)}),m=s.match(/^\s*(\d+)/);return m&&m[1]==="3"?"3":"6"}
  function get(){try{var u=new URLSearchParams(location.search).get("g");if(u&&N[u])return u;var v=JSON.parse(localStorage.getItem(K)||"null");return N[v]?v:"6"}catch(e){return "6"}}
  function set(g){if(!N[g])return;try{localStorage.setItem(K,JSON.stringify(g))}catch(e){}}
  /* اسم المعلم لكل مادة وصف على هذا الجهاز */
  function tchKey(s,g){return (s||"sci")+(g||get())}
  function tchGet(s,g){try{var S=JSON.parse(localStorage.getItem("mijhar:school")||"{}")||{};return (S.tchs&&S.tchs[tchKey(s,g)])||""}catch(e){return ""}}
  function tchSet(s,g,v){try{var S=JSON.parse(localStorage.getItem("mijhar:school")||"{}")||{};S.tchs=S.tchs||{};S.tchs[tchKey(s,g)]=String(v||"").trim().slice(0,60);localStorage.setItem("mijhar:school",JSON.stringify(S))}catch(e){}}
  window.MJG={ofId:ofId,ofCls:ofCls,get:get,set:set,name:function(g){return N[g||get()]},
    idOk:function(id,g){return ofId(id)===(g||get())},clsOk:function(c,g){return ofCls(c)===(g||get())},
    tchGet:tchGet,tchSet:tchSet};
})();
