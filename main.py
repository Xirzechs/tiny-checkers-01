import json,os,urllib.request as q
U=os.environ["MAKEFUN_ENV_URL"]
def P(p,b):return json.load(q.urlopen(q.Request(U+p,json.dumps(b).encode())))
D=(1,1,-1,-1);E=(-1,1,-1,1);Z=((0,1),(2,3))
S=[-1]*128;J=[-1]*128
for a in range(32):
 r=a>>2;f=(a&3)*2+(r&1)
 for d in range(4):
  x=r+D[d];y=f+E[d]
  if 0<=x<8 and 0<=y<8:S[a*4+d]=x*4+(y>>1)
  x+=D[d];y+=E[d]
  if 0<=x<8 and 0<=y<8:J[a*4+d]=x*4+(y>>1)
A=(0,0,2,4,7,11,16,0);M=[0]*32;Y=[0]*32
for a in range(32):
 r=a>>2;f=(a&3)*2+(r&1)
 M[a]=A[r]+3*(2<=r<=5 and 2<=f<=5)-(f in(0,7))+(0,8,4,8)[f//2]*(r==0)
 Y[a]=3*(min(f,7-f)+min(r,7-r))-6
def C(s,t):return(s==0 and t>=28)or(s==1 and t<4)
def V(f,k,o,t,c,r,s,v):
 a=0
 for d in(range(4)if k else Z[s]):
  l=J[f*4+d]
  if l<0 or(o>>l)&1:continue
  m=S[f*4+d]
  if not(t>>m)&1:continue
  a=1;e=c|(1<<m)
  if not k and C(s,l):v.append(r|l<<5|e<<10|1<<42)
  else:V(l,k,o&~(1<<m),t&~(1<<m),e,r,s,v)
 if not a and c:v.append(r|f<<5|c<<10)
def G(B,W,K,s):
 u=(B,W)[s];t=(W,B)[s];o=B|W;v=[]
 m=u
 while m:
  b=m&-m;m^=b;f=b.bit_length()-1
  V(f,(K>>f)&1,o&~(1<<f),t,0,f,s,v)
 if v:return v
 m=u
 while m:
  b=m&-m;m^=b;f=b.bit_length()-1;k=(K>>f)&1
  for d in(range(4)if k else Z[s]):
   t2=S[f*4+d]
   if t2>=0 and not(o>>t2)&1:v.append(f|t2<<5|(1<<42 if not k and C(s,t2)else 0))
 return v
def E(B,W,K,s):
 a=0;p=0
 m=B
 while m:
  b=m&-m;m^=b;f=b.bit_length()-1
  if(K>>f)&1:a+=130;p+=Y[f]
  else:a+=100;p+=M[f]
 m=W
 while m:
  b=m&-m;m^=b;f=b.bit_length()-1;g=31-f
  if(K>>f)&1:a-=130;p-=Y[g]
  else:a-=100;p-=M[g]
 n=(B|W).bit_count()
 z=a+p+int(a*(24-n)/96)
 return z if s==0 else -z
def A(B,W,K,s,m,y):
 f=m&31;t=(m>>5)&31;w=(m>>42)&1;c=(m>>10)^w<<32
 if s==0:B2=(B&~(1<<f))|(1<<t);W2=W&~c
 else:W2=(W&~(1<<f))|(1<<t);B2=B&~c
 k=(K&~c)&~(1<<f)
 if((K>>f)&1)or w:k|=1<<t
 return B2,W2,k,1-s,0 if c else y+1
TT={};KL=[0]*256;HI=[0]*2048;ND=[0];LM=[0];AB=[False];BD=15000;MT=100000
def N(B,W,K,s,y,d,a,b,p):
 ND[0]+=1
 if LM[0]and ND[0]>=LM[0]:AB[0]=True;return 0
 if y>=40:return 0
 h=(B,W,K,s,y)
 e=TT.get(h);tm=e[3]if e else-1
 if e and e[0]>=d:
  v=e[1]
  if e[2]==1 or(e[2]==2 and v>=b)or(e[2]==3 and v<=a):return v
 z=G(B,W,K,s)
 if not z:return-MT+p
 if d<=0 and not(z[0]>>10):return E(B,W,K,s)
 o=[]
 for m in z:
  x=0
  if m==tm:x=6e6
  elif(m>>10)!=0:
   n=(m>>10).bit_count();x=5e6+n*40
  elif(m>>42)&1:x=4e6
  elif m==KL[p*2]:x=3e6+1
  elif m==KL[p*2+1]:x=3e6
  else:x=HI[s*1024+(m&1023)]
  o.append((-x,m))
 o.sort()
 a0=a;bs=-MT-1;bm=z[0]
 for _,m in o:
  B2,W2,K2,s2,y2=A(B,W,K,s,m,y)
  v=-N(B2,W2,K2,s2,y2,d-1,-b,-a,p+1)
  if AB[0]:return 0
  if v>bs:bs=v;bm=m
  if v>a:a=v
  if a>=b:
   if not(m>>10)and not(m>>42)&1:
    if KL[p*2]!=m:KL[p*2+1]=KL[p*2];KL[p*2]=m
    HI[s*1024+(m&1023)]+=d*d+1
   break
 TT[h]=(d,bs,1+(bs>=b)+(bs<=a0)*2,bm)
 return bs
def R(B,W,K,s,y,ms):
 if len(ms)==1:return ms[0]
 ND[0]=0;AB[0]=False;bs=ms[0]
 for d in range(1,65):
  LM[0]=BD if d>1 else 0
  a=-MT-1;sc=[]
  for m in ms:
   B2,W2,K2,s2,y2=A(B,W,K,s,m,y)
   v=-N(B2,W2,K2,s2,y2,d-1,-MT-1,-a,1)
   if AB[0]:break
   sc.append((v,m))
   if v>a:a=v
  if AB[0]:break
  sc=sorted(sc,key=lambda x:-x[0]);ms=[m for _,m in sc];bs=ms[0]
  if sc[0][0]>=MT-128:break
 return bs
def Q(n):return(int(n[1])-1)*4+(ord(n[0])-97)//2
def BD_(t):
 f=t.split();B=W=K=0
 for i,c in enumerate(f[0]):
  j='bBwW'.find(c)
  if j+1:
   if j<2:B|=1<<i
   else:W|=1<<i
   if j&1:K|=1<<i
 return B,W,K,f[1]!='b',int(f[2])
def MV(t,B,W,K,s):
 p=[Q(t[i:i+2])for i in range(0,len(t),2)]
 f=p[0];l=p[-1];c=0
 for a,b in zip(p,p[1:]):
  if abs((a>>2)-(b>>2))==2:
   ra=a>>2;fa=(a&3)*2+(ra&1);rb=b>>2;fb=(b&3)*2+(rb&1)
   c|=1<<S[a*4+(rb<ra)*2+(fb>fa)]
 w=1 if C(s,l)and not((K>>f)&1)else 0
 return f|l<<5|c<<10|w<<42
def CH(g):
 B,W,K,s,y=BD_(g['position']);L=g['legal_moves']
 ms=[MV(t,B,W,K,s)for t in L]
 return L[ms.index(R(B,W,K,s,y,ms))]
while True:
 g=P('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  try:mv=CH(g)
  except Exception:mv=g['legal_moves'][0]
  try:g=P('/move',{'game':g['game'],'move':mv})
  except Exception:
   try:g=P('/resign',{'game':g['game']})
   except Exception:break
