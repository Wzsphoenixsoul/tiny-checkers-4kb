import json,os,sys,urllib.request,urllib.error
U=os.environ.get('MAKEFUN_ENV_URL')or sys.exit('no')
F='abcdefgh'
def post(p,b):
 r=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={'content-type':'application/json'})
 try:
  with urllib.request.urlopen(r)as q:return json.load(q)
 except urllib.error.HTTPError as e:sys.exit(f'{p} HTTP {e.code} {e.read().decode()}')
def bd(pos):
 d={};s=pos.split()[0]
 for i,ch in enumerate(s):d[F[(i%4)*2+(i//4)%2]+str(i//4+1)]=ch
 return d
def sq(m):return[m[i:i+2]for i in range(0,len(m),2)]
def apply(bd,m,me):
 nb=dict(bd);p=sq(m);pc=nb[p[0]];nb[p[0]]='.'
 for i in range(len(p)-1):
  a=p[i];b=p[i+1]
  mid=chr((ord(a[0])+ord(b[0]))//2)+str((int(a[1])+int(b[1]))//2)
  if mid in nb and nb[mid]in('b','B','w','W'):nb[mid]='.'
 last=p[-1];far='8'if me=='black'else'1'
 nb[last]=pc
 if last[1]==far:nb[last]=last[0]+('B'if me=='black'else'W')
 return nb
def ev(bd,me):
 s=0
 for q,ch in bd.items():
  r=int(q[1])
  if ch=='b':s+=100+2*(8-r)
  elif ch=='w':s-=100+2*(r-1)
  elif ch=='B':s+=130+3*min(r,9-r)
  elif ch=='W':s-=130+3*min(r,9-r)
 return s if me=='black'else-s
def gen(bd,me):
 own='b'if me=='black'else'w';opp='w'if me=='black'else'b'
 fdir=1 if me=='black' else -1
 far='8'if me=='black'else'1'
 one=[];cap=[]
 def jumps(q,ch,path,rm):
  man=ch.islower()
  dirs=[(fdir,-1),(fdir,1)]if man else[(-1,-1),(-1,1),(1,-1),(1,1)]
  cf=ord(q[0])-96;cr=int(q[1])
  found=False
  for dr,df in dirs:
   cf2=cf+df;nr2=cr+dr;cf3=cf+df*2;nr3=cr+dr*2
   if 0<cf2<9 and 0<nr2<9 and 0<cf3<9 and 0<nr3<9:
    nq2=chr(96+cf2)+str(nr2);nq3=chr(96+cf3)+str(nr3)
    if nq2 in rm:continue
    t=bd.get(nq2,'.')
    if t in(opp,opp.upper()) and bd.get(nq3,'.')=='.':
     found=True
     np=path+[nq3]
     if man and nq3[1]==far:cap.append(''.join(np))
     else:jumps(nq3,ch,np,rm|{nq2})
  if not found:cap.append(''.join(path))
 for q,ch in bd.items():
  if ch not in(own,own.upper()):continue
  man=ch.islower()
  dirs=[(fdir,-1),(fdir,1)]if man else[(-1,-1),(-1,1),(1,-1),(1,1)]
  cf=ord(q[0])-96;cr=int(q[1])
  for dr,df in dirs:
   cf2=cf+df;nr=cr+dr
   if 0<cf2<9 and 0<nr<9:
    nq=chr(96+cf2)+str(nr);t=bd.get(nq,'.')
    if t=='.':one.append(q+nq)
    elif t in(opp,opp.upper()):
     cf3=cf+df*2;nr3=cr+dr*2
     if 0<cf3<9 and 0<nr3<9:
      nq3=chr(96+cf3)+str(nr3)
      if bd.get(nq3,'.')=='.':jumps(nq3,ch,[q,nq3],{nq})
 if cap:return list(set(cap))
 return list(set(one))
def ab(bd,me,legal,d):
 if d==0:return ev(bd,me)
 if not legal: return -9999 if me=='black' else 9999
 opp='white'if me=='black'else'black'
 best=-99999
 for m in legal:
  nb=apply(bd,m,me)
  nl=gen(nb,opp)
  v=-ab(nb,opp,nl,d-1)
  if v>best:best=v
 return best
def pick(pos,legal,me,game):
 bd0=bd(pos)
 if len(legal)==1:return legal[0]
 opp='white'if me=='black'else'black'
 best=99999;bm=legal[0]
 for m in legal:
  nb=apply(bd0,m,me)
  nl=gen(nb,opp)
  v=ab(nb,opp,nl,5)
  if v<best:best=v;bm=m
 return bm
while 1:
 g=post('/game',{})
 if g['status']=='done':break
 g=post('/move',{'game':g['game'],'move':pick(g['position'],g['legal_moves'],g['colour'],g['game'])})
 if g.get('wins')is not None:print(f'{g['wins']}w {g['draws']}d {g['losses']}l')
