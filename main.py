from os import getenv,listdir,makedirs
from json import loads
M=lambda x:((s:=sorted(x))[len(s)//2]+s[len(s)-1>>1])/2
R=lambda x,k:sorted(x)[len(x)*k//4]
def F(x,y):
 a=sum(x)/len(x);b=sum(y)/len(y);s=sum((p-a)*(q-b)for p,q in zip(x,y))/(sum((p-a)**2 for p in x)or 1);return b-s*a,s
def C(t,v):
 s=sorted(v);n=len(s);d=2*M(s);k=max(range(1,n-2),key=lambda i:s[i+1]/(s[i]or 1e-9)if s[i]<=d else 0,default=0);h=(s[k]*s[k+1])**.5 if s[k+1]/(s[k]or 1e-9)>=2.6 and n-1-k>=5 else 0
 A=[p for p in zip(t,v)if p[1]>h];m=len(A)
 if m<15 or A[-1][0]-A[0][0]<14:return 4,-1
 AY=[p[1]for p in A];P=[A[i]for i in range(m)if AY[i]<=2.2*(z:=M(AY[max(0,i-3):i+4]))or any(AY[j]>2*z for j in range(max(0,i-4),min(m,i+5))if j!=i)]
 T,Y=zip(*P);n=len(P);e=T[0];B={}
 for x,y in P:B.setdefault(int((x-e)//3),[]).append(y)
 b,w,nb=zip(*[(e+3*k+1.5,M(B[k]),len(B[k]))for k in sorted(B)]);N=len(w);S=[M(w[i-1:i+2])if 0<i<N-1 else w[i]for i in range(N)];E=[max(S[max(0,i-2):i+1])for i in range(N)];W=lambda i,k:M(S[i:i+k]);H=lambda v:sum(x<v for x in b);j2=max(2,H(e+35));E1=E[1:j2];o=R(E1,1);ew=R(E1,3);z=W(N-4,4);zE=M(E[-4:]);G=lambda v:sum(x<v for x in T);SC=lambda j,a,c,w:next((k for k in range(j,n)if Y[k]>a and M(Y[k:k+w])>c),n)
 def onset(l,lo,hi,su,blv):
  u=l-o;j0=SC(lo,o+.25*u,o+su*u,5 if su>.4 else 13)
  if j0>=n:return b[-1],N-1
  bj=min(N-1,H(T[j0]));A=max(0,bj-12);bl=blv or((R(S[A:bj],1)if bj>=12 else M(S[A:bj]))if bj>=3 else o);D=l-bl
  if hi<999:
   sb=hi-1;g=bl+.19*D;j=SC(G(b[sb]-6),g,g,1);return max(t[0],min(t[-1],(T[j-1]+T[j])/2 if 0<j<n else b[sb])),sb
  L10=max(0,bj-10);i=next((k for k in range(bj,L10,-1)if S[k-1]<=bl+.2*D),L10)
  Q=min(N,bj+11);i50=next((k for k in range(i,Q)if S[k]>o+.5*u),999);i90=next((k for k in range(i50,Q)if S[k]>o+.9*u),999)
  lo2=max(0,i-12);hi2=min(N,bj+12);bc=min(range(max(lo2+4,i-8),min(bj+7,hi2-1)),key=lambda c:sum(min(abs(S[k]-(M(S[lo2:c])if k<c else (f:=F(b[c:hi2],S[c:hi2]))[0]+f[1]*b[k])),o*.35)for k in range(lo2,hi2)),default=i);B=S[bc];P=b[bc]
  if S[hi2-1]>bl+.15*D:
   A6=max(1,bj-6);rw=sorted(S[A:A6]);ew2=R(E[A:A6],3)if bj>=8 else ew;thr=bl+max((.15 if D<2 else .03)*D,.9*(rw[-2]-rw[1])if len(rw)>3 else 0,(ew2-o)*(.9 if bj>=8 else 1.25));ii=next((k for k in range(max(0,i-8),min(N,bj+12))if min(S[k:k+6])>thr),bc);on=None;m2=min(N-1,bc+12);s6=s3=0
   if bc+6<N:s6=S[bc+6]-B;s3=S[bc+3]-B
   if bc+6<N and ii<=bc+1 and B<bl+.25*D and s6>.27*D and(S[m2]-B-s6)*6/max(1,m2-bc-6)>1.4*s6 and s3>0 and s6-s3>.8*s3:
    on=2*P-36*(B-bl)/s6-b[bc+3];on+=4*(on<P-24);on=min(max(on,P-27),P-3)
   if on is None:
    if ii<bc-1 and bc>=i50-2:on=P-1.5
    elif ii<=bc+1 and B>bl+.5*D and S[ii]>bl+.5*D:
     j=SC(G(P-6),bl+.55*D,bl+.65*D,7);on=(T[j-1]+T[j])/2 if 0<j<n else P-1.5
    else:
     f=i90-i<=3;q5=S[ii]>bl+.5*D;j=G(max(b[ii]-(9 if ii>bc+2 else 3 if ii<bc else 6),P-9,b[i90]-9 if f else 0));t1=S[ii]-.05*D if q5 else bl+min(.28,.28*D);t2=l-.1*D if q5 else bl+(.65*D if f else .04*D);j=SC(j,t1,t2,5 if not q5 and f else 21);on=max((T[j]-1.5 if T[j]-T[j-1]>6 else(T[j-1]+T[j])/2)if 0<j<n else P-1.5,P-18)
     if bl+.05*D<B<=bl+.22*D and 3<=bc and bc+6<N and s3>1.5*max(B-S[bc-3],.01) and s6-s3>s3 and S[bc+2]>B:
      c=P-14*(B-bl)/(S[bc+2]-B)
      if P-32<=c<on:on=c
  else:on=P-1.5
  return max(t[0],min(t[-1],on)),max(bc,i)
 d0=next((i for i in range(4,N)if W(i,3)>o*1.12),0);pk=max(w[i]if nb[i]>=3 else S[i]for i in range(d0,N));pkb=d0+w[d0:].index(max(w[d0:]));q=pk-o;h5=o+.5*q;lo=G(b[d0]-7.5)
 if pk>o*1.18:
  el=[];i=n-1
  while i>=0 and(not el or T[el[-1]]-T[i]<=4):el+=[i]*(Y[i]>h5);i-=1
  ev=[Y[i]for i in el[::-1]];ewR=max([W(i,3)for i in range(N-3)if min(S[i+3:])<=o+.25*q]+[o]);eb=min(N-1,H(T[el[-1]]))if el else 0;mr0=any(sum(W(k,3)>max(o+.5*(z-o),o*1.05)for k in range(i,i+6))>=4 for i in range(max(0,eb-7)))
  if 2<=len(el)<=5 and not mr0 and T[-1]-T[el[-1]]<14 and Y[-1]>h5 and ev[-1]>=max(ev)*.85 and M(ev)>ewR*1.08:return 4,-1
 rec=sum(abs(i-pkb)>7 and w[i]>h5 for i in range(N));rn=0;rr=0
 for i in range(pkb,N):
  rr=rr+1 if S[i]>o+.3*q else 0;rn=max(rn,rr)
 sb=next((i for i in range(pkb,1,-1)if S[i-1]<=h5),1)
 ews=max([W(i,3)for i in range(max(1,sb-2))]+[o]);on=onset(pk,lo,sb+1,.5,ews)[0];j0=SC(lo,o+.25*q,o+.5*q,5)
 if pkb<=N-3 and pk>o*1.3 and pk>ews*1.12 and rec==0 and z<o+.55*q and rn<6 and j0<n and(max(Y[j0:j0+30])>Y[j0]*1.02 or j0==0 or T[j0]-T[j0-1]<3):return 2,on
 jm=max(S[i+2]-S[i]for i in range(N-2))
 if z<=o*1.16 and zE<=o*1.22 and(jm<o*.08 or zE<=o*1.12):return 3,-1
 lvl=z if z>o*1.12 else zE*.95;on,c=onset(lvl,lo,999,.22,0);ewR=max(E[:c+3]+[o]);thr=o+.25*(z-o)
 if any(S[i]<=thr and S[i+1]<=thr for i in range(c+2,N-1))and zE<=ewR*1.15:return 3,-1
 s0=c+3;sl2=F(b[s0:],S[s0:])[1]if N-s0>=6 else 0
 r=sl2*(b[-1]-b[s0])
 if(r>o*.28 or sl2>o*.0046 and r>.2*(lvl-o))and z>M(S[s0:s0+4])*1.05:return 0,on
 return 1,on
I=getenv("MAKEFUN_INPUT_DIR","/input");O=getenv("MAKEFUN_OUTPUT_DIR","/output");makedirs(O,exist_ok=1);L="sustained_rise step_stable spike_recovery no_change insufficient_data".split()
for f in listdir(I):
 if f[-3:]==".in":
  try:d=loads(open(I+"/"+f).read());l,on=C(d["timestamps"],d["values"])
  except:l,on=3,-1
  open(O+"/"+f[:-3]+".out","w").write('{"label":"%s","onset_time":%s}'%(L[l],"null"if on<0 else on))
