import os,json,urllib.request as R
E=os.environ.get('MAKEFUN_ENV_URL','')
sq=lambda i:chr(97+(i%4)*2+(i//4)%2)+str(i//4+1)
ix=lambda s:(int(s[1])-1)*4+(ord(s[0])-97)//2
def cr(i):
 r=i//4
 return (i%4)*2+r%2,r
TT={}
TTN=0
def gen(b,tm):
 f=1 if tm>0 else-1
 caps,reg=[],[]
 for i in range(32):
  v=b[i]
  if not v or(v>0)!=(tm>0):continue
  c,r=cr(i)
  drs=(f,-f) if abs(v)==2 else(f,)
  for dr in drs:
   for dc in(-1,1):
    nc,nr=c+dc,r+dr
    if not(0<=nc<8 and 0<=nr<8 and not(nc+nr)&1):continue
    j=nr*4+nc//2
    if b[j] and(b[j]>0)!=(tm>0):
     lc,lr=nc+dc,nr+dr
     if not(0<=lc<8 and 0<=lr<8 and not(lc+lr)&1):continue
     li=lr*4+lc//2
     if b[li]:continue
     nb=list(b);nb[j]=0;nb[i]=0
     nv=v
     if abs(v)==1 and((tm>0 and lr==7)or(tm<0 and lr==0)):nv=2 if tm>0 else-2
     nb[li]=nv
     caps+=_ex(tuple(nb),(i,li),li,nv,tm)
    elif not b[j]:reg.append((i,j))
 if caps:
  caps.sort(key=lambda m:-len(m))
  return caps
 return reg
def _ex(b,seq,cur,val,tm):
 c,r=cr(cur)
 if abs(val)==1 and((tm>0 and r==7)or(tm<0 and r==0)):return[seq]
 ext=[]
 for dr in(-1,1):
  for dc in(-1,1):
   nc,nr=c+dc,r+dr
   if not(0<=nc<8 and 0<=nr<8 and not(nc+nr)&1):continue
   li=nr*4+nc//2
   if b[li] and(b[li]>0)!=(tm>0):
    lc,lr=nc+dc,nr+dr
    if not(0<=lc<8 and 0<=lr<8 and not(lc+lr)&1):continue
    ni=lr*4+lc//2
    if b[ni]:continue
    nb=list(b);nb[li]=0
    nv=val
    if abs(val)==1 and((tm>0 and lr==7)or(tm<0 and lr==0)):nv=2 if tm>0 else-2
    nb[ni]=nv
    ext+=_ex(tuple(nb),seq+(ni,),ni,nv,tm)
 return ext if ext else[seq]
def ap(b,mv,tm):
 nb=list(b);v=nb[mv[0]];nb[mv[0]]=0
 for k in range(1,len(mv)):
  ca,ra=cr(mv[k-1]);cb,rb=cr(mv[k])
  nb[(ra+rb)//2*4+(ca+cb)//2//2]=0
 la=mv[-1];c,r=cr(la)
 if abs(v)==1 and((tm>0 and r==7)or(tm<0 and r==0)):v=2 if tm>0 else-2
 nb[la]=v
 return tuple(nb)
def ev(b,tm):
 s=0
 bk=bw=0
 for i,v in enumerate(b):
  if not v:continue
  p=100 if abs(v)==1 else 170
  r=i//4;c=(i%4)*2+r%2
  a=(7-r)*5 if v>0 else r*5
  ct=3 if 2<=r<=5 and 2<=c<=5 else 0
  bk_=(r==0 if v>0 else r==7)
  bk+=1 if bk_ else 0
  if v>0:s+=p+a+ct+(8 if bk_ else 0)
  else:s-=(p+a+ct+(8 if not bk_ else 0))
 return s*tm
def root(b,tm,bud=50000):
 global TTN
 TTN=0
 TT.clear()
 best=None
 for d in range(2,20):
  n=[bud]
  _,best=_ab(b,tm,d,-99999,99999,n)
  if best is None or n[0]<=0:break
 return best
def _ab(b,tm,dep,a,be,n):
 global TTN
 if n[0]<=0:return ev(b,tm),None
 n[0]-=1
 ms=gen(b,tm)
 if not ms:return-9999,None
 if dep<=0:return _q(b,tm,a,be,n),None
 tkey=(b,tm)
 if tkey in TT and TT[tkey][0]>=dep:
  s,_,_=TT[tkey]
  if s>=be:return be,None
  if s<=a:return a,None
 bs,bm=-99999,None
 for mv in ms:
  t,_=_ab(ap(b,mv,tm),-tm,dep-1,-be,-a,n)
  s=-t
  if s>bs:bs,bm=s,mv
  if s>a:a=s
  if a>=be:break
 if TTN<4000:
  TT[tkey]=(dep,a,bm)
  TTN+=1
 return a,bm
def _q(b,tm,a,be,n):
 n[0]-=1
 st=ev(b,tm)
 if st>be:return st
 if st>a:a=st
 ms=gen(b,tm)
 if not ms:return a
 if len(ms[0])<3:
  ca,ra=cr(ms[0][0]);cb,rb=cr(ms[0][1])
  if abs(ca-cb)<2:return a
 for mv in ms:
  t,_=_ab(ap(b,mv,tm),-tm,0,-be,-a,n)
  s=-t
  if s>a:a=s
  if a>=be:break
 return a
def go():
 while True:
  st=json.loads(R.urlopen(E+'/game').read())
  if st.get('done'):break
  b=tuple(st['board'])
  tm=1 if st.get('to_move')=='black' else-1
  mv=root(b,tm,50000)
  if mv is None:break
  d=json.dumps({"move":''.join(sq(i) for i in mv)}).encode()
  R.urlopen(R.Request(E+'/move',data=d,headers={"Content-Type":"application/json"},method='POST'))
  if st.get('trial_over'):break
go()
