import json,re
M={"it":"it.piccardo","nl":"nl.siregar","sv":"sv.bernstrom","pt":"pt.elhayek","pl":"pl.bielawskiego","no":"no.berg","az":"az.mammadaliyev","uz":"uz.sodik","ps":"ps.abdulwali","so":"so.abduh","ha":"ha.gumi","hi":"hi.farooq","ta":"ta.tamil"}
CY={'а':'a','б':'b','в':'v','г':'g','д':'d','е':'e','ё':'yo','ж':'j','з':'z','и':'i','й':'y','к':'k','л':'l','м':'m','н':'n','о':'o','п':'p','р':'r','с':'s','т':'t','у':'u','ф':'f','х':'x','ц':'ts','ч':'ch','ш':'sh','щ':'sh','ъ':'ʼ','ь':'','э':'e','ю':'yu','я':'ya','ў':'oʻ','қ':'q','ғ':'gʻ','ҳ':'h'}
def uzlat(t):
    out=[];prev=' '
    for ch in t:
        lo=ch.lower();up=ch!=lo
        if lo=='е' and (not prev.isalpha() or prev.lower() in 'аеёиоуўэюяъь'):r='ye'
        elif lo in CY:r=CY[lo]
        else:r=ch
        if up and r:r=r[0].upper()+r[1:]
        out.append(r);prev=ch
    return ''.join(out)
for l,f in M.items():
    d={}
    for line in open(f+".txt",encoding="utf-8"):
        m=re.match(r'^(\d+)\|(\d+)\|(.*)$',line.rstrip("\n"))
        if not m:continue
        s,a,t=int(m[1]),int(m[2]),m[3].strip()
        if l=="uz":t=uzlat(t)
        d.setdefault(str(s),[]).append(t)
    assert len(d)==114 and sum(map(len,d.values()))==6236,l
    json.dump(d,open(f"/home/claude/namaz/k/t-{l}.json","w"),ensure_ascii=False,separators=(",",":"))
    print(l,d["1"][0][:60])
