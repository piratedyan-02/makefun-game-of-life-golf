import os
f=os.listdir('/input')[0]
s=open('/input/'+f).read().split()
R,C,T=map(int,s[:3])
L={(r,c)for r in range(R)for c in range(C)if'#'==s[3+r][c]}
for _ in range(T):
 n={}
 for r,c in L:
  for a in-1,0,1:
   for b in-1,0,1:
    if a|b:
     k=r+a,c+b
     n[k]=n.get(k,0)+1
 L={k for k,v in n.items()if 0<=k[0]<R and 0<=k[1]<C and(v==3 or v==2 and k in L)}
open('/output/'+f[:-3]+'.out','w').write('\n'.join(''.join('#'if(r,c)in L else'.'for c in range(C))for r in range(R)))
