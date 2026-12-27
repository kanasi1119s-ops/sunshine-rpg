"""音質の点（Audiobox Aesthetics の PQ / CE）で、いくつかの音をくらべる: python3 score.py [--sec 60] 名前=ファイル …（用意: pip install audiobox_aesthetics、モデルは /tmp/hf）"""
import sys,os,warnings,numpy as np,soundfile as sf,torch; warnings.filterwarnings("ignore")
os.environ.setdefault("HF_HOME","/tmp/hf"); os.environ.setdefault("HF_HUB_OFFLINE","1")
from audiobox_aesthetics.infer import initialize_predictor
torch.set_num_threads(2); P=initialize_predictor()
def score(x,sr,seg=10):
    q=[]
    for s in range(0,max(1,len(x)-int(4*sr)),int(seg*sr)):
        c=x[s:s+int(seg*sr)]; r=np.sqrt((c**2).mean()); 
        if r<1e-4: continue
        c=np.clip(c*(0.09/r),-.99,.99); q.append((P.forward([{"path":torch.tensor(c.T,dtype=torch.float32),"sample_rate":sr}])[0],len(c)))
    w=sum(l for _,l in q); return {k:sum(d[k]*l for d,l in q)/w for k in ("PQ","CE","PC","CU")}
if __name__=="__main__":
    a=sys.argv[1:]; sec=0
    if a[0]=="--sec": sec=float(a[1]); a=a[2:]
    for f in a:
        n,p=f.split("=",1); x,sr=sf.read(p,dtype="float32",always_2d=True); x=x[:int(sec*sr)] if sec else x; d=score(x,sr); print(n.ljust(26)," ".join(f"{k} {v:.2f}" for k,v in d.items()),flush=True)
