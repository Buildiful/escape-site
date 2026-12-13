# Optional audio regeneration: Python, NumPy, SciPy and FFmpeg.
# Bundled audio plays without this script or its dependencies.
import numpy as np, subprocess, wave, io
from pathlib import Path
from scipy.signal import butter,sosfilt
SR=24000
p=Path(__file__).resolve().parents[1]/'assets'/'scenes';p.mkdir(parents=True,exist_ok=True)
rng=np.random.default_rng(731)
def noise(d,lo,hi):
 n=rng.normal(0,1,int(SR*d)); n=sosfilt(butter(2,[lo,hi],btype='bandpass',fs=SR,output='sos'),n);return n/(np.max(np.abs(n))+1e-9)
def signal(d,f,end=None):
 t=np.arange(int(SR*d))/SR;return np.sin(2*np.pi*(f*t+((end or f)-f)*t*t/(2*d)))
def env(x,a=.008,r=.09):
 t=np.arange(len(x))/SR;return x*np.minimum(1,t/a)*np.minimum(1,np.maximum(0,(len(x)/SR-t)/r))
def hit(d=.12,lo=250,hi=5000):
 t=np.arange(int(SR*d))/SR;return env(noise(d,lo,hi)*np.exp(-t/(d/4)),.002,.018)
def ring(f,d=.45):
 t=np.arange(int(SR*d))/SR;return env((signal(d,f)+.24*signal(d,f*2.76)+.1*signal(d,f*4.07))*np.exp(-t/(d/3)),.003,.08)
def sweep(d,lo,hi): return env(noise(d,lo,hi),.08,.12)
def motor(d,f=95):
 t=np.arange(int(SR*d))/SR;return env((signal(d,f)+.25*signal(d,f*2)+.6*noise(d,100,1500))*(.7+.3*np.sin(2*np.pi*18*t)),.12,.17)
def steps(count=3): return [(i*.22,hit(.17,60,900),.26) for i in range(count)]
def chimes(freqs):return [(i*.11,ring(f,.6),.19) for i,f in enumerate(freqs)]
# Every number has its own authored, scene-matched event sequence.
scenes={
1:('Closing latch, soft footsteps',[(0,hit(.19,90,1100),.48),(.15,ring(220,.22),.13)]+[(.38+i*.22,hit(.16,80,750),.2) for i in range(2)]),
19:('Lamp switch, electrical flicker, warm glow',[(0,hit(.065,600,6000),.42),(.06,motor(.33,120),.18),(.29,ring(660,.48),.17)]),
7:('Paper star charts rustling',[(0,sweep(.4,750,5500),.26),(.3,sweep(.34,500,4500),.2)]),
24:('Brass telescope swivel and metallic stop',[(0,motor(.66,105),.25),(.57,hit(.14,500,4500),.3),(.65,ring(440,.34),.12)]),
3:('Wooden drawer scraping open, end-stop',[(0,hit(.08,130,1400),.3),(.07,sweep(.68,100,1800),.42),(.65,hit(.17,70,850),.44)]),
28:('Small metal key jingles',[(0,ring(1160,.25),.27),(.09,ring(1720,.27),.2),(.19,ring(850,.34),.2)]),
12:('Key turns, cabinet latch and glass clinks',[(0,hit(.09,600,6500),.32),(.13,hit(.10,200,3000),.37),(.32,ring(1450,.55),.16),(.39,ring(1900,.46),.13)]),
5:('Glass plate lifted, soft archival shimmer',[(0,hit(.12,950,5000),.19)]+[(.19+i*.14,ring(f,.54),.12) for i,f in enumerate([440,550,660])]),
22:('Paper note unfolds',[(0,sweep(.28,800,6500),.31),(.21,hit(.13,850,4500),.2),(.34,sweep(.35,600,4000),.24)]),
16:('Door creak, several clock ticks',[(0,env(signal(.42,130,260),.1,.1),.13),(.31,hit(.18,100,1300),.3)]+[(.5+i*.14,hit(.045,900,5500),.23) for i in range(4)]),
30:('One surviving clock ticking',[(i*.29,hit(.065,750,4500),.34 if i%2==0 else .23) for i in range(4)]),
9:('Pendulum swings, tick-tock',[(0,sweep(.38,180,900),.1),(.32,hit(.075,350,3600),.32),(.68,hit(.07,600,4000),.26)]),
26:('Curtain swishes aside',[(0,sweep(.72,350,3800),.34),(.46,sweep(.37,150,2300),.16)]),
14:('Orrery gears gently whir',[(0,motor(1.05,75),.25)]+[(.17+i*.19,hit(.065,250,3000),.16) for i in range(5)]),
2:('Small indicator light pings',[(0,hit(.06,1000,6000),.23),(.09,ring(880,.55),.26)]),
21:('Map illumination, two soft rising tones',[(0,motor(.38,150),.12)]+chimes([440,587,740])),
11:('Projector starts, mechanical flutter',[(0,hit(.08,250,3600),.26),(.1,motor(.88,110),.29),(.28,ring(660,.3),.11)]),
29:('Stars appear in a sparkling trail',chimes([660,880,1100,1320,1760])),
6:('Small wooden box is set down',[(0,hit(.22,75,700),.55),(.22,hit(.11,150,1500),.22)]),
18:('Small switch clicks into place',[(0,hit(.055,1000,6500),.38),(.14,hit(.09,250,3800),.29),(.22,ring(520,.3),.12)]),
25:('Gallery lamps flicker on in succession',[(i*.16,hit(.05,500,5500),.22) for i in range(4)]+[(.35,motor(.55,120),.16),(.65,ring(740,.36),.12)]),
4:('Quiet photographic gallery, nostalgic shimmer',chimes([392,494,587])),
15:('Photograph paper lifts, gentle discovery tone',[(0,sweep(.38,650,4200),.24),(.4,ring(587,.47),.17)]),
27:('Ascending staircase footsteps',steps(4)),
8:('Dome rolls open, night air and stars',[(0,motor(.92,65),.35),(.55,sweep(.65,200,1600),.22)]+[(.72+i*.12,ring(f,.62),.12) for i,f in enumerate([660,880,1100])]),
23:('Control panel constellation illuminates',chimes([523,659,784,1047])),
13:('Stars fade, a soft descending sweep',[(0,env(signal(.75,880,350),.06,.25),.12),(.32,sweep(.55,500,3000),.15)]),
20:('Quiet hallway footsteps',steps(3)),
10:('Exit sign buzz and glow',[(0,hit(.07,650,4500),.18),(.08,motor(.57,120),.20),(.29,ring(660,.44),.13)]),
17:('Final lock mechanism, poised to open',[(0,hit(.1,250,4400),.33),(.2,hit(.1,120,1800),.34),(.36,ring(330,.48),.17)]),
31:('Door opens to night air, resolving chimes',[(0,hit(.18,70,1300),.37),(.13,sweep(.75,180,1900),.24)]+[(.46+i*.14,ring(f,.7),.20) for i,f in enumerate([392,523,659,784])])}
for n,(label,events) in scenes.items():
 length=max(int(t*SR)+len(x) for t,x,g in events)+int(.07*SR); y=np.zeros(length)
 for t,x,g in events:
  i=int(t*SR);y[i:i+len(x)]+=g*x
 y=env(y,.003,.04); y=y/max(1,np.max(np.abs(y))/.72)
 b=io.BytesIO()
 with wave.open(b,'wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y*32767).astype('<i2').tobytes())
 subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i','pipe:0','-codec:a','libmp3lame','-b:a','48k',str(p/f'{n}.mp3')],input=b.getvalue(),check=True)
