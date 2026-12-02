import os,json,urllib.request as R
U=os.environ.get('MAKEFUN_ENV_URL','')
S=[];Rk=[];Fl=[]
for r in range(8):
 for c in range(4):
  f=2*c+(r&1);S.append(chr(97+f)+str(r+1));Rk.append(r);Fl.append(f)
M={(Rk[i],Fl[i]):i for i in range(32)}
NB=[]
for i in range(32):
 r=Rk[i];f=Fl[i];t=[]
 for dr,df in ((1,1),(1,-1),(-1,1),(-1,-1)):
  t.append((M.get((r+dr,f+df),-1),M.get((r+2*dr,f+2*df),-1)))
 NB.append(t)
P=[[0]*32 for _ in range(5)]
for i in range(32):
 r=Rk[i];f=Fl[i];c=4 if 2<=r<=5 and 2<=f<=5 else 0
 P[3][i]=100+r*5+c+(5 if r==0 else 0)
 P[1][i]=100+(7-r)*5+c+(5 if r==7 else 0)
 P[4][i]=132+(7 if c else 0);P[0][i]=132+(7 if c else 0)
def ev(b,s):
 t=0;n=0
 for p in b:
  if p:n+=1
 for i,p in enumerate(b):
  if p:
   v=P[p+2][i]
   if n<7 and abs(p)==2:v+=max(0,4-abs(Rk[i]-3)-abs(Fl[i]-3))
   ds=NB[i] if abs(p)==2 else (NB[i][:2] if p>0 else NB[i][2:])
   for a,_ in ds:
    if a>=0 and b[a]==0:v+=2
   t+=v if p*s>0 else -v
 return t
def jumps(b,s,i,p,path,caps,out):
 f=0
 ds=NB[i] if abs(p)==2 else (NB[i][:2] if p>0 else NB[i][2:])
 for a,l in ds:
  if a<0 or l<0:continue
  q=b[a]
  if q and q*s<0 and b[l]==0:
   r=Rk[l]
   if abs(p)==1 and ((p>0 and r==7)or(p<0 and r==0)):
    out.append((path+(l,),caps+(a,)));f=1;continue
   b[i]=0;b[a]=0;b[l]=p
   jumps(b,s,l,p,path+(l,),caps+(a,),out)
   b[i]=p;b[a]=q;b[l]=0;f=1
 if not f and caps:out.append((path,caps))
def gen(b,s):
 cp=[]
 for i,p in enumerate(b):
  if p*s>0:jumps(b,s,i,p,(i,),(),cp)
 if cp:
  cp.sort(key=lambda m:(-len(m[1]),-(Rk[m[0][-1]] if s>0 else 7-Rk[m[0][-1]]),m[0]));return cp
 ms=[]
 for i,p in enumerate(b):
  if p*s>0:
   ds=NB[i] if abs(p)==2 else (NB[i][:2] if p>0 else NB[i][2:])
   for a,_ in ds:
    if a>=0 and b[a]==0:ms.append(((i,a),()))
 ms.sort(key=lambda m:(-(Rk[m[0][1]] if s>0 else 7-Rk[m[0][1]]),m[0]))
 return ms
def apply(b,m):
 a=m[0][0];e=m[0][-1];p=b[a];cv=[]
 for c in m[1]:cv.append(b[c]);b[c]=0
 b[a]=0;b[e]=p*2 if abs(p)==1 and ((p>0 and Rk[e]==7)or(p<0 and Rk[e]==0)) else p
 return (a,e,p,cv)
def undo(b,m,u):
 a,e,p,cv=u;b[e]=0;b[a]=p
 for c,v in zip(m[1],cv):b[c]=v
TT={};NN=[0];CAPN=16000
class AB(Exception):pass
def sr(b,s,d,a,be,ply):
 NN[0]+=1
 if NN[0]>CAPN:raise AB
 if d<=0:
  st=ev(b,s)
  if d<-8:return st
  ms=gen(b,s)
  if not ms or not ms[0][1]:return st
  if st>=be:return st
  if st>a:a=st
 else:
  ms=gen(b,s)
  if not ms:return -10000+ply
  k=(tuple(b),s,d);e=TT.get(k)
  if e:
   sc,fl=e
   if fl==0:return sc
   if fl==1 and sc>=be:return sc
   if fl==2 and sc<=a:return sc
  else:e=None
 best=-10**9;oa=a
 for m in ms:
  u=apply(b,m);sc=-sr(b,-s,d-1,-be,-a,ply+1);undo(b,m,u)
  if sc>best:best=sc
  if best>a:a=best
  if a>=be:break
 if d>0:
  TT[k]=(best,0 if oa<best<be else (1 if best>=be else 2))
 return best
def root(b,s,legal):
 ms=gen(b,s)
 if len(ms)==1:return ''.join(S[i] for i in ms[0][0])
 if len(TT)>300000:TT.clear()
 order=list(ms);best=order[0]
 for D in (2,4,6,7,8):
  NN[0]=0
  try:
   sc={}
   for m in order:
    u=apply(b,m);sc[m]=-sr(b,-s,D-1,-99999,99999,1);undo(b,m,u)
   order.sort(key=lambda m:(-sc[m],m[0]));best=order[0]
   if D==7 and NN[0]>6400:break
  except AB:break
 return ''.join(S[i] for i in best[0])
def post(p,o):
 q=R.Request(U+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
 with R.urlopen(q) as r:return json.load(r)
def main():
 while 1:
  g=post('/game',{})
  if g.get('status')=='done':break
  while g.get('status')=='your_move':
   w=g['position'].split();s=1 if w[1]=='b' else -1
   b=[{'.':0,'b':1,'B':2,'w':-1,'W':-2}[c] for c in w[0]]
   legal=g['legal_moves'];mv=root(b,s,legal) if len(legal)>1 else legal[0]
   if mv not in legal:mv=max(legal,key=len)
   try:g=post('/move',{'game':g['game'],'move':mv})
   except Exception:
    legal=[x for x in legal if x!=mv]
    if not legal:break
    g=post('/move',{'game':g['game'],'move':legal[0]})
if __name__=='__main__':main()
