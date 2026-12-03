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
 if st:on=b[next((i for i in range(d,N)if S[i]>bl+.65*D),N-1)]
 else:
  on=b[d]-1.5;j=next((k for k in range(n)if T[k]>=b[max(d,ii)]-9),n)
  while j<n:
   if Y[j]>bl+.06*D and M(Y[j:j+5])>bl+.1*D:on=(T[j-1]+T[j])/2 if j else T[j];break
   j+=1
  if ii<=d+4 and d+6<N and S[d]<bl+.28*D and S[d+6]-S[d]>1.8*max(S[d+3]-S[d],.001):on=max(on-16*(S[d]-bl)/(S[d+6]-S[d]),b[d]-24)
 H=o+.5*q;X=[];i=n-1
 while i>=0 and(not X or T[X[-1]]-T[i]<=4):X+=[i]*(Y[i]>H);i-=1
 if 2<=len(X)<=5 and T[-1]-T[X[-1]]<14 and Y[-1]>H and Y[-1]>=max(Y[i]for i in X)*.85 and not any(S[i]>H and S[i+1]>H for i in range(N-6)):return 4,-1
 K=w.index(P);rec=sum(1 for i in range(N)if abs(i-K)>7 and w[i]>H)
 if P>o*1.35 and P>z*1.3 and z<o+.6*q and rec==0:
  bl2=max(S[:max(1,K-2)]);j=next((k for k in range(n)if T[k]>=b[K]-6),n);ons=b[K]-1.5
  while j<n:
   if Y[j]>bl2+.19*(P-bl2):ons=(T[j-1]+T[j])/2 if j else T[j];break
   j+=1
  return 2,ons
 if z<=o*1.16 and max(S[i+2]-S[i]for i in range(N-2))<o*.08:return 3,-1
 if z<=max(S[:d+3])*1.15 and any(S[i]<=o+.2*(z-o)and S[i+1]<=o+.2*(z-o)for i in range(d+2,N-1)):return 3,-1
 if z>M(S[d+3:d+6]or[z])*1.05 and z>M(S[-7:-4]or[z])*1.02:return 0,on
 return 1,on
f=os.listdir("/input")[0];t,v=eval(open("/input/"+f).read()).values();l,on=C(t,v);open("/output/"+f[:-3]+".out","w").write(f'{{"label":"{"sustained_rise step_stable spike_recovery no_change insufficient_data".split()[l]}","onset_time":{on if on>=0 else "null"}}}')
