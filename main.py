import os
M=lambda x:((s:=sorted(x))[len(s)//2]+s[len(s)-1>>1])/2
def C(t,v):
 s=sorted(v);h=max([s[i]for i in range(len(s)-1)if s[i+1]>2.6*s[i]and len(s)-i>5]+[0]);A=[p for p in zip(t,v)if p[1]>h];T=[p[0]for p in A];Y=[p[1]for p in A];n=len(A)
 if n<15 or T[-1]-T[0]<14:return 4,-1
 A=[p for i,p in enumerate(A)if p[1]<=3*M([q[1]for q in A[max(0,i-3):i+4]])];T=[p[0]for p in A];Y=[p[1]for p in A];n=len(A);e=T[0];B={}
 for x,y in A:B.setdefault(int((x-e)//3),[]).append(y)
 b=[e+3*k+1.5 for k in sorted(B)];w=[M(B[k])for k in sorted(B)];N=len(w);S=[M(w[i-1:i+2])if 0<i<N-1 else w[i]for i in range(N)];o=sorted(S[:12])[3];P=max(w);z=M(S[-4:]);q=P-o
 if P<=o*1.18:return 3,-1
 d=next((i for i in range(4,N)if M(S[i:i+3])>o*1.12),0);L=z if z>o*1.12 else P;bl=sorted(S[max(0,d-12):d])[(d-max(0,d-12))//4]if d>=3 else o;D=L-bl
 ii=next((i for i in range(N-5)if min(S[i:i+6])>bl+max(.03*D,(max(S[max(0,d-9):d-3])-o)*.9 if d>=9 else .03*D)),N-1)
 st=max(S[i+1]-S[i]for i in range(max(0,d-1),min(N-1,d+3)))>.3*D
 if st:
  i=next((i for i in range(max(d,ii-2),N)if S[i]>bl+.55*D),N-1);on=b[i];j=next((k for k in range(n-1)if T[k]>=b[i]-6),n-1)
  while j<n-1:
   if Y[j]>bl+.35*D and M(Y[j:j+5])>bl+.5*D and S[min(sum(1 for x in b if x<T[j]),N-1)]>max(bl+.65*D,max(S[:max(1,ii-2)])+.05*D):on=b[ii]-1 if T[j]<b[ii]-4.5 else T[j]-1.5;break
   j+=1
 else:
  on=b[d]-1.5;j=next((k for k in range(n)if T[k]>=b[max(d,ii)]-15),n)
  while j<n:
   if Y[j]>bl+.03*D and M(Y[j:j+5])>bl+.06*D and T[min(j+4,n-1)]-T[j]<12 and M(Y[j+5:j+10]or Y[j:j+5])>bl+.05*D and S[min(sum(1 for x in b if x<T[j])+1,N-1)]>bl+.06*D and S[min(sum(1 for x in b if x<T[j])+2,N-1)]>bl+.06*D:on=T[j]-1.5;break
   j+=1
  if on<b[ii]-9 and max(S[ii:ii+6])>bl+.15*D and max(S[min(sum(1 for x in b if x<on),N-1):min(sum(1 for x in b if x<on),N-1)+3])>bl+.2*D:on=b[next((i for i in range(ii,N)if S[i]>bl+.3*D),ii)]-6
  if on>b[ii]-3 and ii>=8 and ii<=d+4 and d+6<N and S[d]<bl+.28*D and S[d+6]-S[d]>1.8*max(S[d+3]-S[d],.001):on=max(b[ii]-12+20*(S[ii]-bl)/D,b[d]-6 if .05*D<S[d+3]-S[d]<.15*D else 0)
  if on<b[d]-3 and d-ii<2 and d+6<N and S[d+6]-S[d]<=1.8*max(S[d+3]-S[d],.001):on=max(b[d]-3,b[ii]-9)
  if on<b[d]-3 and ii<12 and d+3<N and S[d+3]-S[d]>.18*D and S[min(sum(1 for x in b if x<on),N-1)]<bl+.08*D:on=b[d]-1.5
  if on<b[d]-3 and ii<10 and S[d]>bl+.3*D:on=b[d]+4.5
  if on>b[ii]+3 and ii>=12 and S[ii]<bl+.25*D and .03<(S[ii]-S[max(0,ii-3)])/D<.1:on=b[ii]-9-60*max(0,.12-(S[ii]-S[max(0,ii-3)])/D)
 H=o+.5*q;X=[];i=n-1
 while i>=0 and(not X or T[X[-1]]-T[i]<=4):X+=[i]*(Y[i]>H);i-=1
 if 2<=len(X)<=5 and T[-1]-T[X[-1]]<14 and Y[-1]>H and Y[-1]>=max(Y[i]for i in X)*.85 and not any(S[i]>H and S[i+1]>H for i in range(N-6)):return 4,-1
 K=w.index(P);rec=sum(1 for i in range(N)if abs(i-K)>7 and S[i]>H);rn=0;rr=0
 for x in S:rr=rr+1 if x>o+.3*q else 0;rn=max(rn,rr)
 if P>o*1.3 and P>z*1.25 and z<o+.6*q and rec==0 and K<=N-4 and (S[K]>o*1.25 or P>o*1.45) and rn<=10 and (z<o+.32*q or (P>o*2.2 and S[K]<z*1.15) or (z<o+.45*q and S[-1]<S[K]-.25*q and S[-1]<S[-6]-.05*q) or (min(S[K+2:-3]or[z])<o+.25*q and S[K]>z*1.3)) and len(pts:=[T[i]for i in range(n)if abs(T[i]-b[K])<=7.5 and Y[i]>o+.45*q])>=3 and pts[-1]-pts[0]>=(4 if P<o*1.7 else 2.5):
  bl2=max(sorted(S[:max(1,K-2)])[(max(1,K-2))//4],.7*max(S[:max(1,K-2)]));j=next((k for k in range(n)if T[k]>=b[K]-15),n);ons=b[K]-1.5
  while j<n:
   if Y[j]>bl2+.15*(P-bl2) and M(Y[j:j+5])>bl2+.3*(P-bl2) and T[min(j+4,n-1)]-T[j]<12:ons=T[j]-.5;break
   j+=1
  return 2,ons
 if b[-1]-b[ii]<14 and z<o*1.25:return 3,-1
 if max(S[-5:])<o*1.15 and z<o*1.16:return 3,-1
 if sum(1 for i in range(max(0,ii-3))if S[i]>o+.6*(z-o))>=3 and z<o*1.35:return 3,-1
 if sum(1 for i in range(min(N-1,ii+2))if S[i]>o+.6*(z-o) and S[i+1]<=o+.3*(z-o))>=2 and z<o*1.35:return 3,-1
 if any(S[i]>z*.95 and S[i+1]>z*.95 for i in range(max(0,ii-6))) and z<o*1.35:return 3,-1
 if z<=o*1.16 and max(S[i+2]-S[i]for i in range(N-2))<o*.08:return 3,-1
 if z<=max(S[:d+3])*1.15 and any(S[i]<=o+.2*max(z-o,0)+.02*o and S[i+1]<=o+.2*max(z-o,0)+.02*o and S[i+2]<=o+.2*max(z-o,0)+.02*o and max(S[ii:i])>o+.5*(z-o) for i in range(ii+6,N-2)):return 3,-1
 ko=next((i for i in range(N)if b[i]>=on),N-1);s0=min(ko+3,N-2);sx=sum(b[s0:]);sy=sum(S[s0:]);m=N-s0;sxx=sum(x*x for x in b[s0:]);sxy=sum(b[k]*S[k]for k in range(s0,N));sl2=(m*sxy-sx*sy)/max(1e-9,m*sxx-sx*sx);r=sl2*(b[-1]-b[s0]);s1=min(s0+6,N-2);sx=sum(b[s1:]);sy=sum(S[s1:]);m=N-s1;sxx=sum(x*x for x in b[s1:]);sxy=sum(b[k]*S[k]for k in range(s1,N));sl3=(m*sxy-sx*sy)/max(1e-9,m*sxx-sx*sx)
 if (r>o*.28 or sl2>o*.0046 and r>o*.22)and (sl3*(b[-1]-b[s1])>o*.25 or z<o*1.55 and M(S[-4:])>M(S[-14:-10])*1.08 or M(S[-4:])>M(S[-14:-10])*1.22) and z>M(S[s0:s0+3]or[z])*1.03 and not(M(S[-4:])<=M(S[-14:-10])+.04*(z-o) and (max(S[ko:min(N,ko+15)])-S[ko])>.7*(z-o)):return 0,on
 return 1,on
f=os.listdir("/input")[0];t,v=eval(open("/input/"+f).read()).values();l,on=C(t,v);open("/output/"+f[:-3]+".out","w").write(f'{{"label":"{"sustained_rise step_stable spike_recovery no_change insufficient_data".split()[l]}","onset_time":{on if on>=0 else "null"}}}')
