"""Audio relajante para el video de Calma Mental: colchón suave (acorde Re sus2 con reverberación), aire muy grave que sube al inhalar y baja al exhalar,
y un cuenco tibetano suave al inicio de cada inhalación y exhalación. Todo sintetizado, sin música de terceros."""
import wave, numpy as np
SR=44100
def _sin(f,t,ph=0.0): return np.sin(2*np.pi*f*t+ph)
def _filtro(x,fn):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); X*=fn(f); return np.fft.irfft(X,len(x))
def _reverb(x,seg=3.2,mezcla=0.45,semilla=11):
    r=np.random.default_rng(semilla); n=int(seg*SR); ir=r.standard_normal(n)*np.exp(-np.arange(n)/SR*2.6)
    ir=_filtro(ir,lambda f:1/(1+(f/2500.0)**2)); ir[0]=0; ir/=np.abs(ir).sum()*0.18
    N=len(x)+n; y=np.fft.irfft(np.fft.rfft(x,N)*np.fft.rfft(ir,N),N)[:len(x)]
    return x*(1-mezcla)+y*mezcla
def _cuenco(t0,f0,amp,n):
    t=np.arange(n)/SR-t0; m=t>=0; y=np.zeros(n)
    for k,(r,a,d) in enumerate(((1,1.0,5.5),(2.76,0.45,3.8),(5.40,0.18,2.2),(8.93,0.07,1.2))):
        env=np.where(m,np.minimum(t/0.02,1.0)*np.exp(-np.clip(t,0,None)/d),0.0)
        y+=a*env*(_sin(f0*r,np.clip(t,0,None))+_sin(f0*r*1.004,np.clip(t,0,None))*0.6)
    return y*amp
def audio(total,t_resp,salida):
    n=int(total*SR); t=np.arange(n)/SR
    # colchón: Re2, La2, Re3, La3, Mi4 con pares apenas desafinados y vaivenes lentos
    notas=((73.42,0.5,11.0),(110.0,0.5,13.0),(146.83,0.7,9.0),(220.0,0.6,15.0),(329.63,0.3,17.0))
    pad=np.zeros(n)
    for i,(f,a,per) in enumerate(notas):
        lfo=0.65+0.35*np.sin(2*np.pi*t/per+i*1.3)
        pad+=a*lfo*(_sin(f,t)+0.7*_sin(f*1.0022,t,0.7)+0.5*_sin(f*0.9978,t,1.9))
    pad=_reverb(pad)
    pad*=0.075/np.sqrt(np.mean(pad**2))*0.4
    # aire grave que respira (inhala 4 s sube, exhala 6 s baja)
    r=np.random.default_rng(3); ruido=r.standard_normal(n)
    ruido=_filtro(ruido,lambda f:(1/(1+(f/650.0)**4))*(f/(f+150.0)))
    ruido/=np.abs(ruido).max()
    env=np.full(n,0.12,np.float32)
    for c in range(2):
        for dur,a,b,ini in ((4,0.12,1.0,t_resp+c*10),(6,1.0,0.12,t_resp+c*10+4)):
            s=int(ini*SR); m=int(dur*SR); u=np.linspace(0,1,m); sm=u*u*(3-2*u); env[s:s+m]=a+(b-a)*sm
    env=_filtro(env.astype(np.float64),lambda f:1/(1+(f/2.0)**2))
    aire=ruido*env*0.075
    # cuencos
    cu=np.zeros(n)
    for c in range(2):
        cu+=_cuenco(t_resp+c*10,293.66,0.085,n)       # inicio de la inhalación
        cu+=_cuenco(t_resp+c*10+4,220.0,0.05,n)       # inicio de la exhalación
    cu=_reverb(cu,seg=3.0,mezcla=0.35,semilla=5)
    cu+=_cuenco(total-5.0,293.66,0.06,n)*0.0
    x=pad+aire+cu
    x*=np.clip(t/2.0,0,1)*np.clip((total-t)/2.5,0,1)
    x=_filtro(x,lambda f:1/(1+(f/3800.0)**2))          # sin agudos ásperos
    x=x/np.abs(x).max()*0.7
    st=np.repeat((x*32767).astype(np.int16)[:,None],2,axis=1)
    wav=salida+'.wav'
    with wave.open(wav,'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())
    return wav
