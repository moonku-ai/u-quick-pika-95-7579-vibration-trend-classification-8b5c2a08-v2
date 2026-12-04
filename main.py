import json,os
from collections import deque
from math import log10,sqrt
def M(a):
 a=sorted(a);n=len(a)
 return a[n//2] if n%2 else (a[n//2-1]+a[n//2])/2
def C(t,v):
 l=[log10(x) for x in v];n=len(l);s=sorted(l);g=0;gi=-1
 for i in range(n-1):
  d=s[i+1]-s[i]
  if d>g:g,gi=d,i
 T=-.85
 if g>.35 and s[gi]<-.7:T=(s[gi]+s[gi+1])/2
 ta=[t[i] for i in range(n) if l[i]>T];la=[l[i] for i in range(n) if l[i]>T];m=len(ta)
 if m<15 or ta[-1]-ta[0]<14:return "insufficient_data",None
 k=min(12,m//3);b=M(la[:k]);d0=M([abs(x-b) for x in la[:k]]) or .01
 thr=min(.12,max(.05,3*1.4826*d0*sqrt(1/6+1/k)))
 for w in (4,5,6,8):
  for i in range(m-w):
   if la[i]<=b+thr and la[i+1]<=b+thr:continue
   lb=M(la[i-12:i]) if i>=12 else b;wn=la[i:i+w]
   if M(wn[:3])<lb+thr or M(wn)<lb+max(thr,.15):continue
   af=la[i+w:i+w+12]
   if len(af)<3:continue
   pk=10**M(wn);b0=10**lb
   if M(af)>log10(b0+.5*(pk-b0)):continue
   on=ta[i];pre=[x for x in ta if x<on];po=[x for x in ta if x>=on]
   if len(pre)>=6 and pre[-1]-pre[0]>=10 and len(po)>=7 and po[-1]-po[0]>=14:return "spike_recovery",on
 R=[M(la[j:j+6]) for j in range(m-5)];dq=deque();dep=None
 for i in range(6,m-5):
  ix=i-6
  while dq and R[dq[-1]]<=R[ix]:dq.pop()
  dq.append(ix)
  while dq and ta[dq[0]]<ta[i]-21:dq.popleft()
  hm=R[dq[0]] if dq else -99;af=la[i:i+6]
  if max(af)<=b+.05:continue
  be=la[i-6:i];bb=M(be);md=M([abs(x-bb) for x in be]) or .01
  se=1.4826*md*sqrt(1/3);wd=max(0.,abs(M(be[3:])-M(be[:3]))-2*1.4826*md*sqrt(2/3))
  th=max(.05,2.5*se+wd)
  if M(af)<=bb+th or M(af)<=hm+.04:continue
  j=i
  while j<i+6 and M(la[j:j+3])<=bb+.5*th:j+=1
  if j>=i+6:continue
  on=ta[j];pre=[x for x in ta if x<on]
  if len(pre)<6 or pre[-1]-pre[0]<10:continue
  if M(la[-6:])<=b+thr:continue
  po=[x for x in ta if x>=on]
  if len(po)<7 or po[-1]-po[0]<14:return "insufficient_data",None
  dep=j;break
 if dep is None:
  if M(la[-12:])-b>.10:
   st=next((i for i in range(m) if i>=6 and ta[i]-ta[0]>=10),m)
   for i in range(st,m-5):
    if M(la[i:i+6])>b+thr and M(la[i+12:i+18])>b+thr:
     on=ta[i];pre=[x for x in ta if x<on];po=[x for x in ta if x>=on]
     if len(pre)>=6 and pre[-1]-pre[0]>=10 and len(po)>=7 and po[-1]-po[0]>=14:return "sustained_rise",on
     return "insufficient_data",None
  return _R(ta,la,b,thr)
 on=ta[dep];pl=la[dep:];q=len(pl)//4
 if q>=3 and M(pl[3*q:])-M(pl[q:2*q])>thr:
  a=max(0,dep-12);e=min(m,dep+24);nn=e-a
  s1=[0.];s2=[0.];sT=[0.];sU=[0.];sY=[0.]
  for i in range(a,e):
   y=la[i];x=ta[i];s1.append(s1[-1]+y);s2.append(s2[-1]+y*y);sT.append(sT[-1]+x);sU.append(sU[-1]+x*x);sY.append(sY[-1]+x*y)
  bc=dep;bs=None
  for c in range(a+6,e-5):
   k1=c-a;m1=s1[k1]/k1;f1=s2[k1]-k1*m1*m1;k2=e-c
   sx=sT[nn]-sT[k1];sxx=sU[nn]-sU[k1];sxy=sY[nn]-sY[k1];sy=s1[nn]-s1[k1];syy=s2[nn]-s2[k1]
   dn=k2*sxx-sx*sx;f2=syy-sy*sy/k2
   if dn>0:f2-=(k2*sxy-sx*sy)**2/(k2*dn)
   ss=f1+max(f2,0.)
   if bs is None or ss<bs:bs,bc=ss,c
  P=M(la[max(0,dep-6):dep])+.5*thr
  for j in range(max(0,dep-12),m-6):
   if M(la[j:j+3])>P and M(la[j+3:j+6])>P:return "sustained_rise",min(ta[bc],ta[j])
  return "sustained_rise",ta[bc]
 return "step_stable",on
def _R(ta,la,b,thr):
 m=len(ta);f=m;i=m-1;rn=0
 while i>=0 and m-1-i<12:
  if la[i]>b+thr:rn=0
  else:
   rn+=1
   if rn>=2:f=i+2;break
  i-=1
 else:f=i+1
 if f>=m:return "no_change",None
 cn=sum(1 for x in la[f:] if x>b+thr)
 if cn<2:return "no_change",None
 if cn>5:return "insufficient_data",None
 er=max((M(la[i:i+6]) for i in range(0,max(0,f-5))),default=-99)
 if er>M(la[f:])-thr:return "no_change",None
 mid=.5*(ta[f-1]+ta[f]) if f>0 else ta[f]
 if ta[-1]-mid<7:return "insufficient_data",None
 return "no_change",None
I=os.environ.get("MAKEFUN_INPUT_DIR","/input");O=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
os.makedirs(O,exist_ok=True)
for fn in os.listdir(I):
 if fn.endswith(".in"):
  d=json.load(open(os.path.join(I,fn)));lb,on=C(d["timestamps"],d["values"])
  json.dump({"label":lb,"onset_time":on},open(os.path.join(O,fn[:-3]+".out"),"w"))
