"""Original miniature for plucked strings, breath tones, water and distant bells."""
import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io.wavfile import write
from pathlib import Path
fs=48000
N=30*fs
rng=np.random.default_rng(1597)
u=rng.uniform
stereo=np.zeros((N,2))
def length(start,dur):return np.arange(min(N-int(fs*start),int(fs*dur)))/fs
def place(data,at,pan=0):
    i=int(at*fs);n=min(len(data),N-i)
    stereo[i:i+n]+=data[:n,None]*np.sqrt([.5-pan*.5,.5+pan*.5])
def filtered(band,n):
    return sosfilt(butter(2,band,fs=fs,btype='bandpass',output='sos'),rng.normal(size=n))
def string(at,note,pan,gain,bell=False):
    f=440*2**((note-69)/12)
    t=length(at,6 if bell else 3.6)
    phases=t*2*np.pi*f
    x=np.zeros_like(t)
    ratios=(1.,2.003,2.781,4.28,5.41,6.36) if bell else (1.,2.001,3.004,4.01,5.023,6.036,7.06,8.09)
    for k,r in enumerate(ratios):
        amp=1/(1+k**1.38)
        bend=.21*r*(1-np.exp(-t*32))
        x+=amp*(np.sin(r*phases+bend)+.38*np.sin(r*phases*1.00176+.38))*np.exp(-t*(.82 if bell else 1.86)*(1+.193*k))
    if not bell:x+=filtered([1650,5700],len(t))*.36*np.exp(-t*109)
    x*=1-np.exp(-t*(340 if not bell else 58))
    place(x*gain,at,pan)
def breath(at,note,dur,gain=.081):
    f=440*2**((note-69)/12)
    t=length(at,dur)
    ph=2*np.pi*f*t-.26*np.sin(2*np.pi*4.7*t)*(1-np.exp(-t*3))+.46*np.exp(-21*t)
    signal=np.sin(ph)+.19*np.sin(ph*2+.13)+.075*np.sin(ph*3+.41)
    signal+=.12*filtered([1250,3250],len(t))
    signal*=np.minimum(1,np.maximum(0,(dur-t)/.245))*np.minimum(1,t/.13)
    place(signal*gain,at,.28)
t=np.arange(N)/fs
for i in [0,1]:
    wind=filtered([103,550],N)
    flow=filtered([630,2700],N)
    stereo[:,i]+=.058*wind+.027*flow*(.78+.23*np.sin(t*1.7+i)+.21*np.cos(t*2.81))
# Five tones on D, with two-bar call and answer and a drum during the dragon boats.
for j,(root,run) in enumerate([(38,[62,69,74]),(43,[71,69,67,62]),(45,[64,69,76,74]),(38,[74,76,81,78]),(43,[79,74,71,67]),(45,[69,71,76]),(47,[74,71,66]),(43,[62,67,71,74]),(45,[76,71,69,64]),(38,[69,62,57])]):
    at=j*3+.025
    string(at,root,-.15,.176)
    string(at+.19,root+7,.27,.102)
    for i,n in enumerate(run):
        string(at+(.39,.787,1.53,2.24)[i]+u(-.018,.018),n,-.34+u(-.23,.21),.104 if i!=2 else .131)
for j in range(12):
    at=8.982+j*.75
    v=length(at,.78)
    drum=np.sin(2*np.pi*(85*v+.74*(1-np.exp(-46*v))))*.23*np.exp(-v*8.9)
    drum+=filtered([178,345],len(v))*np.exp(-v*27)*.83
    place(drum*(.68 if j%4 else .95),at,-.21)
for a,n,d in [(1.54,74,.86),(2.28,69,1.59),(4.4,67,.68),(5.1,69,.68),(5.85,71,1.71),(7.65,74,.78),(8.4,76,.68),(9.21,78,1.3),(10.61,81,.91),(11.52,79,.86),(12.3,74,1.47),(14.08,71,.91),(15.08,69,1.92),(17.25,64,.78),(18,66,1.6),(19.69,69,.69),(20.33,71,1.21),(21.54,74,1.64),(24.04,71,1.28),(25.41,69,.84),(26.33,64,.76),(27.1,62,2.48)]:
    breath(a,n,d)
for a,n in ((.11,86),(5.94,79),(11.96,81),(17.95,78),(23.99,74),(27.06,62)):
    string(a,n,.41,.06,True)
# Early reflections and stereo decay.
for i in [0,1]:
    t0=np.arange(fs*2)/fs
    ir=rng.normal(size=len(t0))*np.exp(-3.1*t0)
    ir[:1493]=0
    ir/=np.linalg.norm(ir)
    stereo[:,i]+=.258*fftconvolve(stereo[:,i],ir)[:N]
stereo*=np.minimum(1,t/.36)[:,None]*np.minimum(1,(30-t)/1.42)[:,None]
y=np.tanh(stereo*1.63)
write('demo/river.wav',fs,np.round(y*28200/np.max(np.abs(y))).astype(np.int16))
