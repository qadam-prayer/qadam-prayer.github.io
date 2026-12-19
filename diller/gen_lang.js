// newlang/*.json -> namaz/lang_extra.js
const fs=require('fs'),w=require('/tmp/load.js');
const TZ={it:"it.piccardo",nl:"nl.siregar",sv:"sv.bernstrom",pt:"pt.elhayek",pl:"pl.bielawskiego",no:"no.berg",az:"az.mammadaliyev",uz:"uz.sodik",ps:"ps.abdulwali",so:"so.abduh",ha:"ha.gumi",hi:"hi.farooq",ta:"ta.tamil"};
const en=w.I18N.en;const out={I18N:{},NIYET:{},MEAN:{},ABD:{},RH:{},PWAL:{},MEALX:{}};
const files=fs.readdirSync('/home/claude/newlang').filter(f=>f.endsWith('.json')).sort();
const deep=(b,o)=>{const r=Array.isArray(b)?[...b]:{...b};for(const k in o){r[k]=(o[k]&&typeof o[k]=='object'&&!Array.isArray(o[k])&&b[k]&&typeof b[k]=='object')?deep(b[k],o[k]):o[k]}return r};
for(const f of files){const l=f.slice(0,-5),d=JSON.parse(fs.readFileSync('/home/claude/newlang/'+f,'utf8'));
  const miss=Object.keys(en).filter(k=>!(k in d.i18n));if(miss.length)console.log(l,'missing i18n',miss.join(','));
  out.I18N[l]=deep(en,d.i18n);out.NIYET[l]=d.niyet;out.ABD[l]=d.abd;out.RH[l]=d.rh;out.PWAL[l]=d.pwa;if(d.meal)out.MEALX[l]=d.meal;
  const m={...d.mean};
  if(TZ[l]){const tz=JSON.parse(fs.readFileSync('/home/claude/namaz/k/t-'+l+'.json','utf8'));const v=(s,a)=>tz[s][a-1];
    m.besmele=m.besmele||[v(1,1)];m.fatiha=m.fatiha||[...[2,3,4,5,6,7].map(a=>v(1,a)),"",m.w.amin];
    m.ihlas=m.ihlas||[1,2,3,4].map(a=>v(112,a));m.felak=m.felak||[1,2,3,4,5].map(a=>v(113,a));m.nas=m.nas||[1,2,3,4,5,6].map(a=>v(114,a));
    m.ayet=m.ayet||[v(2,255),"","","","","","",""];m.rabbenagfir=m.rabbenagfir||[v(14,41)];}
  if(m.fatiha&&m.fatiha.length==7)m.fatiha=[...m.fatiha.slice(0,6),"",m.w.amin];
  if(m.ayet&&m.ayet.length==1)m.ayet=[m.ayet[0],"","","","","","",""];
  const mk=Object.keys(w.MEAN.en).filter(k=>!(k in m));if(mk.length)console.log(l,'missing mean',mk.join(','));
  const wk=Object.keys(w.MEAN.en.w).filter(k=>!(k in (m.w||{})));if(wk.length)console.log(l,'missing w',wk.join(','));
  for(const k in w.MEAN.en){if(Array.isArray(w.MEAN.en[k])&&m[k]&&m[k].length!=w.MEAN.en[k].length)console.log(l,'line count',k,m[k].length,'vs',w.MEAN.en[k].length)}
  if(d.abd.length!=w.ABD.en.length)console.log(l,'abd count');for(const k of ['ilk','gusul','teyem'])if(d.rh[k].length!=w.RH.en[k].length)console.log(l,'rh count',k);
  if(d.pwa.length!=11)console.log(l,'pwa count');
  out.MEAN[l]=m;}
let js="// Ek diller (otomatik üretildi: gen_lang.js). Ana dil kontrolü bekliyor.\n(function(){const W=window,D="+JSON.stringify(out)+";\n";
js+="Object.assign(W.I18N,D.I18N);Object.assign(W.NIYET,D.NIYET);Object.assign(W.MEAN,D.MEAN);Object.assign(W.ABD,D.ABD);Object.assign(W.RH,D.RH);W.PWAL=D.PWAL;W.MEALX=D.MEALX})();\n";
fs.writeFileSync('/home/claude/namaz/lang_extra.js',js);console.log('ok',files.length,'langs',Math.round(js.length/1024)+'KB');
