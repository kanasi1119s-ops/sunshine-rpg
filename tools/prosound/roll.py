"""編曲を目で見る: 全パートの音を、1枚の絵に（横＝小節、縦＝高さ、色＝パート、黒＝歌。下は太鼓）。使い方: python3 tools/prosound/roll.py 台本.py はじめの小節 終わりの小節 出力.png"""
import sys, os, warnings, importlib.util; warnings.filterwarnings("ignore"); H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.join(H, "../../assets-src/ai-songs/_gen")]
def load(f): n = os.path.basename(f)[:-3]; s = importlib.util.spec_from_file_location(n, f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return vars(m)
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; import matplotlib.font_manager as fm
for f in fm.findSystemFonts():
    if "NotoSansCJK" in f or "NotoSansJP" in f or "IPA" in f or "Noto Sans CJK" in f: fm.fontManager.addfont(f); plt.rcParams["font.family"]=fm.FontProperties(fname=f).get_name(); break
G=load(sys.argv[1]); s=G["s"]; a,z=int(sys.argv[2]),int(sys.argv[3]); skip={"kt","k2","pc","mel","wire","imp","gn"}
cols=plt.cm.tab20.colors; fig,(ax,bx)=plt.subplots(2,1,figsize=(24,13),gridspec_kw=dict(height_ratios=[5,1]),sharex=True); n=0
for st in s.P:
    if st in skip: continue
    E=[(q[0],q[1],q[2],q[3]) for g in s.g[st] for N in g.S.values() for q in N] if st in s.g else [e for e in s.ev[st] if not isinstance(e[1],str)]
    E=[e for e in E if a*4<=e[0]<z*4]
    if not E: continue
    c=cols[n%20]; n+=1; ax.barh([e[2] for e in E],[e[1]/4 for e in E],left=[e[0]/4 for e in E],height=.8,color=[(*c[:3],min(1,.35+e[3]/190)) for e in E],label=st)
if "VOX" in G:
    N=[e for e in G["VOX"]["vx"].N["voc"] if a*4<=e[0]<z*4]; ax.barh([e[2] for e in N],[e[1]/4 for e in N],left=[e[0]/4 for e in N],height=1.2,color="black",label="歌")
I=["K","S","SS","HC","HH","P","H","RD","RB","C1","C2","CH","SP","T1","T2","T3","T4"]; inv={v:q for q,v in __import__("songkit").DK.items()}
for st in ("kt","k2","pc"):
    for e in s.ev.get(st,[]):
        if a*4<=e[0]<z*4:
            nm=inv.get(e[1],e[1]); bx.scatter(e[0]/4,I.index(nm) if nm in I else 17,s=max(2,(e[2]/127)**2*60),color="k",marker="|")
bx.set_yticks(range(len(I))); bx.set_yticklabels(I,fontsize=7); bx.invert_yaxis()
for n_,l in G["SC"]:
    b=G["AT"][n_]
    if a<=b<z: ax.axvline(b,color="r",lw=1); ax.text(b+.05,97,n_,color="r",fontsize=13)
for b in range(a,z): ax.axvline(b,color="#ccc",lw=.4,zorder=0); bx.axvline(b,color="#ccc",lw=.4,zorder=0)
ax.set_ylim(26,99); ax.set_xlim(a,z); ax.legend(loc="lower right",ncol=10,fontsize=10); ax.set_yticks(range(28,99,12)); plt.tight_layout(); plt.savefig(sys.argv[4],dpi=62)
