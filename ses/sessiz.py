import sys,subprocess,numpy as np
# en uzun N-1 sessizliği bul, orta noktalarından kes
f,n=sys.argv[1],int(sys.argv[2])
a=np.frombuffer(subprocess.check_output(["ffmpeg","-v","0","-i",f,"-ac","1","-ar","16000","-f","s16le","-"]),np.int16).astype(float)
w=160;e=np.array([np.sqrt(np.mean(a[i:i+w]**2)) for i in range(0,len(a)-w,w)]);db=20*np.log10(e+1)
th=max(db)-38;sil=db<th
runs=[];i=0
while i<len(sil):
    if sil[i]:
        j=i
        while j<len(sil) and sil[j]:j+=1
        runs.append((i,j));i=j
    else:i+=1
inner=[r for r in runs if r[0]>0 and r[1]<len(sil)]
inner=sorted(inner,key=lambda r:r[1]-r[0],reverse=True)[:n-1]
cuts=sorted([(r[0]+r[1])/2*w/16000 for r in inner])
print(" ".join(f"{c:.2f}" for c in cuts), "| sessizlik(sn):"," ".join(f"{(r[1]-r[0])*w/16000:.2f}" for r in sorted(inner)))
