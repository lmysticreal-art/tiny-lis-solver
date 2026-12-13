import os
from bisect import*
E=os.environ.get
i=E('MAKEFUN_INPUT_DIR','/input');o=E('MAKEFUN_OUTPUT_DIR','/output')
n=os.listdir(i)[0]
d=iter(map(int,open(i+'/'+n).read().split()))
r=[]
for _ in range(next(d)):
 a=[]
 for _ in range(next(d)):
  v=next(d);a[(j:=bisect_left(a,v)):j+1]=[v]
 r+=[len(a)]
open(o+'/'+n[:-3]+'.out','w').write('\n'.join(map(str,r))+'\n')
