import json,os,sys,urllib.request,random
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit(1)
R=[i>>2 for i in range(32)]
C=[(i&3)*2+(R[i]&1) for i in range(32)]
def sq(f,r):return (r<<2)+((f-(r&1))>>1) if 0<=f<8 and 0<=r<8 and (f+r)%2==0 else -1
AJ=[[(sq(C[i]+a,R[i]+b),sq(C[i]+2*a,R[i]+2*b)) for a in(-1,1)for b in(-1,1)] for i in range(32)]
A=[0,0,2,4,7,11,16,0];B=[0,0,8,0,4,0,8,0]
PM=[0]*32;PK=[0]*32
for i in range(32):
 f=C[i];r=R[i]
 PM[i]=A[r]+3*(2<=f<=5 and 2<=r<=5)-(f in(0,7))+B[f]*(r==0)
 PK[i]=3*(min(f,7-f)+min(r,7-r))-6
VT=[0]*160
for i in range(32):
 VT[96+i]=100+PM[i];VT[128+i]=130+PK[i];VT[32+i]=-100-PM[31-i];VT[i]=-130-PK[31-i]
def V(p,i):return VT[p*32+i+64]
_z=random.Random(987654321)
Z=[[_z.getrandbits(64) for _ in range(5)] for __ in range(32)]
H=0;SC=0;ND=0;BD=30000;TT={};HS={};KL={};NP=24
class AB(Exception):pass
DS=((0,1,2,3),(0,2),0,(1,3),(0,1,2,3))
def dfs(b,s,q,pc,ph,out):
 f=0
 for d in DS[pc+2]:
  o,l=AJ[q][d]
  if o>=0 and l>=0 and b[o]*s<0 and b[l]==0:
   f=1;cp=b[o];b[q]=0;b[o]=0;b[l]=pc
   if abs(pc)==1 and R[l]==(s+1)*7//2:out.append(ph+(l,))
   else:dfs(b,s,l,pc,ph+(l,),out)
   b[q]=pc;b[o]=cp;b[l]=0
 if f<1<len(ph):out.append(ph)
def caps(b,s):
 c=[];[dfs(b,s,i,p,(i,),c)for i,p in enumerate(b)if p*s>0];return c
def moves(b,s):
 c=caps(b,s)
 if c:return c
 return[(i,AJ[i][d][0])for i,p in enumerate(b)if p*s>0 for d in DS[p+2]if AJ[i][d][0]>=0 and b[AJ[i][d][0]]==0]
def make(b,m):
 global H,SC,NP
 pc=b[m[0]];b[m[0]]=0;H^=Z[m[0]][pc+2];SC-=V(pc,m[0])
 cp=[]
 for a,z in zip(m,m[1:]):
  if abs(R[a]-R[z])==2:
   q=sq((C[a]+C[z])//2,(R[a]+R[z])//2);v=b[q];cp.append((q,v));b[q]=0;H^=Z[q][v+2];SC-=V(v,q);NP-=1
 nc=pc*2 if abs(pc)==1 and R[m[-1]]==(pc+1)*7//2 else pc
 b[m[-1]]=nc;H^=Z[m[-1]][nc+2];SC+=V(nc,m[-1])
 return pc,cp
def um(b,m,pc,cp):
 global H,SC,NP
 nc=b[m[-1]];b[m[-1]]=0;H^=Z[m[-1]][nc+2];SC-=V(nc,m[-1])
 for q,v in cp:
  b[q]=v;H^=Z[q][v+2];SC+=V(v,q);NP+=1
 b[m[0]]=pc;H^=Z[m[0]][pc+2];SC+=V(pc,m[0])
def qs(b,s,a,be,pl,ms):
 global ND
 ND+=1
 if ND>BD:raise AB
 if not ms or abs(ms[0][1]-ms[0][0])<=5:
  st=SC*s*(120-NP)//96
  if st>=be:return be
  if st>a:a=st
 if pl>32:return a
 for m in ms:
  pc,cp=make(b,m)
  try:v=-qs(b,-s,-be,-a,pl+1,caps(b,-s))
  except AB:um(b,m,pc,cp);raise
  um(b,m,pc,cp)
  if v>=be:return be
  if v>a:a=v
 return a
def sr(b,s,d,a,be,pl,nc):
 global ND
 ND+=1
 if ND>BD:raise AB
 if nc>=40:return(-20 if SC*s>0 else 20),None
 k=(H,s);e=TT.get(k);bm=None
 if e and e[0]>=d:
  if e[1]==0:return e[2],e[3]
  if e[1]==1:a=max(a,e[2])
  elif e[1]==2:be=min(be,e[2])
  if a>=be:return e[2],e[3]
  bm=e[3]
 ms=moves(b,s)
 if not ms:return -9**9+pl,None
 if d<=0:return qs(b,s,a,be,pl,ms if abs(ms[0][1]-ms[0][0])>5 else[m for m in ms if not 3<m[1]<28]),None
 ms.sort(key=lambda m:999999 if m==bm else(20000+len(m)if abs(m[1]-m[0])>5 else(10000 if m==KL.get(pl)else HS.get((m[0],m[1]),0))),reverse=True)
 bv=-9**9;best=ms[0];fl=2
 for m in ms:
  pc,cp=make(b,m);j=0 if abs(m[1]-m[0])>5 else nc+1
  try:
   v=-sr(b,-s,d-1,-a-1 if bv>-9**9 else -be,-a,pl+1,j)[0]
   if bv>-9**9 and v>a:v=-sr(b,-s,d-1,-be,-a,pl+1,j)[0]
  except AB:um(b,m,pc,cp);raise
  um(b,m,pc,cp)
  if v>bv:bv=v;best=m
  if v>a:a=v
  if a>=be:
   fl=1
   if j:HS[(m[0],m[1])]=HS.get((m[0],m[1]),0)+d*d;KL[pl]=m
   break
 if len(TT)<100000:TT[k]=(d,fl,bv,best)
 return bv,best
def ch(b,s,nc):
 global ND,H,SC,NP
 ms=moves(b,s)
 if len(ms)<2:return ms[0]
 H=0;SC=0;NP=0
 for i,p in enumerate(b):
  if p:H^=Z[i][p+2];SC+=V(p,i);NP+=1
 ND=0;best=ms[0]
 for d in range(1,40):
  try:v,best=sr(b,s,d,-9**9,9**9,0,nc)
  except AB:break
 return best
u=urllib.request
post=lambda p,b:json.load(u.urlopen(u.Request(U+p,json.dumps(b).encode(),{"content-type":"application/json"})))
def main():
 while True:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   f=g["position"].split()
   b=[(1,2,-1,-2,0)["bBwW.".find(c)] for c in f[0]];s=1 if f[1]=='b' else -1;nc=int(f[2])
   g=post("/move",{"game":g["game"],"move":"".join(chr(97+C[i])+str(R[i]+1) for i in ch(b,s,nc))})
if __name__=="__main__":main()
