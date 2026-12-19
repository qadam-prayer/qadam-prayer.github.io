const vm=require('vm'),fs=require('fs');const ctx={};ctx.window=ctx;vm.createContext(ctx);
for(const f of ['i18n.js','dualar.js','mean.js','safii_data.js','rehber.js'])vm.runInContext(fs.readFileSync('/home/claude/namaz/'+f,'utf8'),ctx);
module.exports=ctx;
