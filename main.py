import json,os,sys,urllib.request,urllib.error
U=os.environ["MAKEFUN_ENV_URL"]
def post(p,b):
 r=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(r) as x:return json.load(x)
 except urllib.error.HTTPError as e:sys.exit(e.read().decode())
ADJ=[];JMP=[]
for i in range(32):
 r,c=i//4,(i%4)*2+(i//4&1);a=[];j=[]
 for dr,dc in((1,-1),(1,1),(-1,-1),(-1,1)):
  r1,c1,r2,c2=r+dr,c+dc,r+2*dr,c+2*dc
  a.append(r1*4+c1//2 if 0<=r1<8 and 0<=c1<8 else -1)
  j.append(r2*4+c2//2 if 0<=r2<8 and 0<=c2<8 else -1)
 ADJ.append(a);JMP.append(j)
NM=lambda i:"abcdefgh"[(i%4)*2+(i//4&1)]+str(i//4+1)
def jumps(B,sq,v):
 s=1 if v>0 else -1;res=[]
 D=(0,1,2,3) if v*v==4 else((0,1) if s>0 else(2,3))
 def dfs(sq,path,jp):
  ext=0
  for d in D:
   m=ADJ[sq][d];l=JMP[sq][d]
   if l>=0 and not B[l] and B[m]*s<0:
    ext=1;o=B[m];B[m]=0;B[l]=v;B[sq]=0
    if v*v==1 and l//4 in(0,7):res.append((path+(l,),jp+(m,)))
    else:dfs(l,path+(l,),jp+(m,))
    B[m]=o;B[l]=0;B[sq]=v
  if not ext and len(path)>1:res.append((path,jp))
 dfs(sq,(sq,),());return res
def moves(B,s):
 caps=[]
 for sq in range(32):
  if B[sq]*s>0:caps+=jumps(B,sq,B[sq])
 if caps:return caps
 res=[]
 for sq in range(32):
  v=B[sq]
  if v*s<=0:continue
  for d in((0,1,2,3) if v*v==4 else((0,1) if s>0 else(2,3))):
   t=ADJ[sq][d]
   if t>=0 and not B[t]:res.append(((sq,t),()))
 return res
def ev(B):
 sc=0
 for i,v in enumerate(B):
  if not v:continue
  r,c=i//4,(i%4)*2+(i//4&1);s=1 if v>0 else -1
  if v*v==1:
   a=r if s>0 else 7-r
   x=100+4*a+(10 if a==6 else 0)+(6 if 2<=r<=5 and 2<=c<=5 else 0)+(4 if a==0 else 0)-(3 if c in(0,7) else 0)
  else:x=290+(6 if 2<=r<=5 and 2<=c<=5 else 0)
  sc+=s*x
 return sc
TT={};ND=[0];BUD=[0]
class TO(Exception):pass
def srch(B,s,depth,al,be,ply,nc):
 ND[0]+=1
 if ND[0]>BUD[0]:raise TO
 if nc>=40:return 0
 mv=moves(B,s)
 if not mv:return -100000+ply
 if depth<=0 and not mv[0][1]:return s*ev(B)
 key=(bytes([x+2 for x in B]),s)
 hit=TT.get(key)
 if hit and hit[0]>=depth:
  if hit[2]==0:return hit[1]
  if hit[2]==1:al=max(al,hit[1])
  else:be=min(be,hit[1])
  if al>=be:return hit[1]
 if hit and hit[3] in mv:mv.remove(hit[3]);mv.insert(0,hit[3])
 mv.sort(key=lambda m:-sum(abs(B[j]) for j in m[1]))
 best=-10**9;bm=None;aa=al
 for m in mv:
  path,jp=m;v=B[path[0]];jv=tuple(B[j] for j in jp)
  B[path[0]]=0
  for j in jp:B[j]=0
  B[path[-1]]=2*s if v*v==1 and path[-1]//4 in(0,7) else v
  val=-srch(B,-s,depth-1,-be,-al,ply+1,0 if jp else nc+1)
  B[path[0]]=v;B[path[-1]]=0
  for j,x in zip(jp,jv):B[j]=x
  if val>best:best=val;bm=m
  if val>al:al=val
  if al>=be:break
 TT[key]=(depth,best,0 if best<=aa else 2 if best>=be else 1,bm)
 return best
def choose(pos,legal):
 f=pos.split();B=[{'.':0,'b':1,'B':2,'w':-1,'W':-2}[ch] for ch in f[0]]
 s=1 if f[1]=='b' else -1;nc=int(f[2])
 if len(legal)==1:return legal[0]
 mv=moves(B,s)
 bystr={''.join(NM(q) for q in m[0]):m for m in mv}
 best=legal[0];ND[0]=0;BUD[0]=5500
 if len(TT)>250000:TT.clear()
 try:
  for depth in range(2,40):
   al=-10**9;bb=None
   for m in mv:
    path,jp=m;v=B[path[0]];jv=tuple(B[j] for j in jp)
    B[path[0]]=0
    for j in jp:B[j]=0
    B[path[-1]]=2*s if v*v==1 and path[-1]//4 in(0,7) else v
    val=-srch(B,-s,depth-1,-10**9,-al,1,0 if jp else nc+1)
    B[path[0]]=v;B[path[-1]]=0
    for j,x in zip(jp,jv):B[j]=x
    if val>al:al=val;bb=m
   if bb:mv.remove(bb);mv.insert(0,bb);best=''.join(NM(q) for q in bb[0])
 except TO:pass
 return best if best in legal else legal[0]
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
