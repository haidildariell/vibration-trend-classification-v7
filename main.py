import json,os
from statistics import median as M
I,O=os.getenv("MAKEFUN_INPUT_DIR","/input"),os.getenv("MAKEFUN_OUTPUT_DIR","/output")
for f in os.listdir(I):
 d=json.load(open(I+"/"+f));t,v=d.values();n=len(v);s=sorted(v)
 g=max(range(n-1),key=lambda i:s[i+1]/s[i])
 A=list(zip(t,v))
 if s[g+1]>4*s[g]and M(s[:g+1])<.15*M(s[g+1:]):A=[p for p in A if p[1]>s[g]]
 L="insufficient_data";X=None
 if A[14:]and A[-1][0]-A[0][0]>=14:
  t,v=zip(*A);n=len(v);w=[M(v[i:i+3])for i in range(n-2)]
  b=M(v[:max(6,n//4)]);e=M(v[3*n//4:]);W=max(w);p=w.index(W);q=M(w[:p][-15:]or[b])
  if p>5 and p<n-5 and W>1.5*q and e<1.3*q:L="spike_recovery";X=t[p]
  elif e>1.15*b:
   z=b*(e/b)**.12;o=0
   for i in range(n-4):
    if M(w[i:i+3])<=z:o=i+1
   h=(n-o)//2;L="sustained_rise"if M(v[o+h:])>1.2*M(v[o:o+h])else"step_stable";X=t[o]
  else:L="insufficient_data"if v[-1]>1.25*b and v[-2]>1.25*b and t[-1]-t[-5]<7 else"no_change"
 open(O+"/"+f[:-3]+".out","w").write(json.dumps({"label":L,"onset_time":X}))
