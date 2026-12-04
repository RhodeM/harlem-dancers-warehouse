import subprocess
segs=[(0,2.90,0.5),(2.90,5.45,3.6),(5.45,8.30,6.4),(8.30,11.33,9.7),(11.33,14.52,12.9),(14.52,20.09,16.4),(20.09,22.30,22.2),(22.30,24.40,25.2),(24.40,25.55,27.2),(25.55,28.05,28.8),(28.05,29.90,31.8),(29.90,31.20,34.3),(31.20,32.32,35.9)]
fc=["anullsrc=r=44100:cl=stereo,atrim=0:45[base]"]
for i,(a,b,t) in enumerate(segs):
    fc.append(f"[0:a]aresample=44100,aformat=channel_layouts=stereo,atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={b-a-0.03:.3f}:d=0.03,adelay={int(t*1000)}|{int(t*1000)}[s{i}]")
fc.append('[base]'+''.join(f'[s{i}]' for i in range(len(segs)))+f"amix=inputs={len(segs)+1}:normalize=0:duration=first,highpass=f=80,acompressor=threshold=0.1:ratio=2.5:attack=5:release=80[vo]")
fc.append("[vo]asplit=2[vo1][key]")
fc.append("[1:a]aresample=44100,aformat=channel_layouts=stereo,atrim=0:45,asetpts=PTS-STARTPTS,afade=t=in:d=0.4,afade=t=out:st=41.8:d=3.2,equalizer=f=2200:t=q:w=1.2:g=-5,volume=0.42[mus]")
fc.append("[mus][key]sidechaincompress=threshold=0.012:ratio=6:attack=20:release=450:makeup=1[ducked]")
fc.append("[vo1][ducked]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[out]")
subprocess.run(['ffmpeg','-v','error','-y','-i','vo_B.mp3','-i','mus_2.mp3','-filter_complex',';'.join(fc),'-map','[out]','-c:a','aac','-b:a','192k','founder_mix.m4a'],check=True)
