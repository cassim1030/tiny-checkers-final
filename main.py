import json,os,time,zlib
import urllib.request as u
E=(os.environ.get("MAKEFUN_ENV_URL")or"").rstrip("/")
F="abcdefgh"
TT={};HI={};KL=[[]]*64;N=[0]
class X(Exception):pass
def sq(t):
 r=int(t[1])-1
 return 4*r+(F.index(t[0])-r%2)//2
def drs(p):
 return(1,-1)if p.isupper()else(1,)if p=="b"else(-1,)
def cp(m):
 return abs(m[1]//4-m[0]//4)==2
def cap(b,i,p,path,out):
 r=i//4;f=2*(i%4)+r%2
 n=len(out)
 for d in drs(p):
  for e in(-1,1):
   r2=r+d;f2=f+e;r3=r+2*d;f3=f+2*e
   if 0<=r3<8 and 0<=f3<8:
    j=4*r2+(f2-r2%2)//2;k=4*r3+(f3-r3%2)//2
    if b[k]=="."and b[j]!="."and b[j].lower()!=p.lower():
     if not p.isupper()and r3==(7 if p=="b"else 0):out.append(path+[k])
     else:
      l=list(b);l[j]=".";l[i]=".";l[k]=p
      cap("".join(l),k,p,path+[k],out)
 if len(out)==n and len(path)>1:out.append(path)
def gen(b,s):
 cs=[];ms=[]
 for i,p in enumerate(b):
  if p.lower()==s:
   cap(b,i,p,[i],cs)
   r=i//4;f=2*(i%4)+r%2
   for d in drs(p):
    for e in(-1,1):
     r2=r+d;f2=f+e
     if 0<=r2<8 and 0<=f2<8:
      j=4*r2+(f2-r2%2)//2
      if b[j]==".":ms.append([i,j])
 return cs or ms
def ap(b,m):
 l=list(b);p=l[m[0]]
 for a,z in zip(m,m[1:]):
  r1=a//4;f1=2*(a%4)+r1%2;r2=z//4;f2=2*(z%4)+r2%2
  if abs(r2-r1)==2:
   rm=(r1+r2)//2;fm=(f1+f2)//2;l[4*rm+(fm-rm%2)//2]="."
  l[a]="."
 l[m[-1]]=p
 q=m[-1]//4
 if(p=="b"and q==7)or(p=="w"and q==0):l[m[-1]]=p.upper()
 return"".join(l)
def ev(b,s):
 t=0
 for i,p in enumerate(b):
  if p==".":continue
  v=300+(8 if i in(13,14,17,18)else 0)if p.isupper()else 100+4*(i//4 if p=="b"else 7-i//4)
  t+=(v,-v)[p.lower()!=s]
 return t
def qs(b,s,a,be,q,tp,pl,mp):
 N[0]+=1
 if N[0]>6000:raise X
 if q>=40 or tp>=mp:return 0
 st=ev(b,s)
 if st>=be:return be
 if st>a:a=st
 o="w"if s=="b"else"b"
 for m in gen(b,s):
  if not cp(m):continue
  v=-qs(ap(b,m),o,-be,-a,0,tp+1,pl+1,mp)
  if v>a:a=v
  if a>=be:return be
 return a
def neg(b,s,d,a,be,pl,q,tp,mp):
 N[0]+=1
 if N[0]>6000:raise X
 if q>=40 or tp>=mp:return 0
 if d<=0:return qs(b,s,a,be,q,tp,pl,mp)
 k=(zlib.crc32(b.encode()),s)
 e=TT.get(k);bm=None
 if e:
  bm=e[3]
  if e[0]>=d:
   if e[2]==0:return e[1]
   if e[2]==1 and e[1]>=be:return e[1]
   if e[2]==2 and e[1]<=a:return e[1]
 ms=gen(b,s)
 if not ms:return-100000+pl
 o="w"if s=="b"else"b"
 ms.sort(key=lambda m:(m!=bm,-len(m),m not in KL[pl],-HI.get((m[0],m[-1]),0)))
 best=-1000000;bestm=None;oa=a
 for m in ms:
  v=-neg(ap(b,m),o,d-1,-be,-a,pl+1,0 if cp(m)else q+1,tp+1,mp)
  if v>best:best=v;bestm=m
  if best>a:a=best
  if a>=be:
   if not cp(m):
    if m not in KL[pl]:KL[pl]=[m]+KL[pl][:1]
    HI[(m[0],m[-1])]=HI.get((m[0],m[-1]),0)+d*d
   break
 TT[k]=(d,best,0 if oa<best<be else 1 if best>=be else 2,bestm)
 return best
def pick(g):
 p=g["position"].split();b=p[0];tp=g.get("plies",0);mp=g.get("max_plies",400)
 legal=g["legal_moves"]
 c=b[sq(legal[0][:2])].lower()
 o="w"if c=="b"else"b"
 q0=int(p[2])
 N[0]=0
 ms=[[sq(m[i:i+2])for i in range(0,len(m),2)]for m in legal]
 try:
  for d in range(1,11):
   sc=[]
   for m in ms:
    sc.append((-neg(ap(b,m),o,d-1,-1000000,1000000,1,0 if cp(m)else q0+1,tp+1,mp),m))
   sc.sort()
   ms=[m for _,m in sc]
 except X:pass
 return"".join(F[2*(i%4)+(i//4)%2]+str(i//4+1)for i in ms[0])
def post(p,y):
 for t in range(3):
  try:
   r=u.Request(E+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
   with u.urlopen(r,timeout=30)as s:return json.load(s)
  except Exception:
   if t==2:return None
   time.sleep(.5)
g=post("/game",{})
while g and g["status"]!="done":
 w=0
 while g["status"]!="your_move"and w<4:
  time.sleep(.35);w+=1;g=post("/game",{})
  if not g:break
 if not g or g["status"]!="your_move":break
 while g["status"]=="your_move":
  if not g["legal_moves"]:break
  g=post("/move",{"game":g["game"],"move":pick(g)})
  if not g:break
 if g and g["status"]=="your_move"and not g["legal_moves"]:break
 g=post("/game",{})
