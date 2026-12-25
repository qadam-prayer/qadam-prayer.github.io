import sys,subprocess,json
# kullanım: bol.py kaynak.mp3 anahtar n  → q/<anahtar>-i.mp3 (n=1 ise tek parça)
src,key,n=sys.argv[1],sys.argv[2],int(sys.argv[3]);out=sys.argv[4] if len(sys.argv)>4 else '/home/claude/namaz/q'
dur=float(subprocess.check_output(["ffprobe","-v","0","-show_entries","format=duration","-of","csv=p=0",src]))
cuts=[]
if n>1:
    r=subprocess.check_output(["python3","/home/claude/ses/sessiz.py",src,str(n)]).decode().split('|')[0].split()
    cuts=[float(x) for x in r]
    assert len(cuts)==n-1,(key,len(cuts))
b=[0]+cuts+[dur];res={}
for i in range(n):
    name=f"{key}-{i}" if not key.startswith('w-') else key
    o=f"{out}/{name}.mp3"
    subprocess.run(["ffmpeg","-y","-v","0","-ss",f"{b[i]:.3f}","-to",f"{b[i+1]:.3f}","-i",src,
      "-af","silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.06,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.12,areverse,afade=t=in:d=0.02",
      "-ac","1","-ar","44100","-b:a","48k",o],check=True)
    res[name]=round(float(subprocess.check_output(["ffprobe","-v","0","-show_entries","format=duration","-of","csv=p=0",o])),2)
print(json.dumps(res))
