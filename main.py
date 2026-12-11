import os
from bisect import*
E=os.getenv
I=E('MAKEFUN_INPUT_DIR','/input');O=E('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0];a=[*map(int,open(I+'/'+f).read().split())];t=a[0];p=1;o=[]
while t:
 t-=1;n=a[p];p+=1;d=[]
 for x in a[p:p+n]:
  j=bisect_left(d,x);d[j:j+1]=x,
 p+=n;o+=[len(d)]
print(*o,sep='\n',file=open(O+'/'+f[:-3]+'.out','w'))
