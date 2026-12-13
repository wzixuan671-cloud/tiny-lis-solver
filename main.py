import os,bisect as b
f=os.listdir('/input')[0];a=[*map(int,open('/input/'+f).read().split())];p=1;o=''
for _ in[0]*a[0]:
 n=a[p];p+=1;d=[]
 for x in a[p:p+n]:j=b.bisect_left(d,x);d[j:j+1]=x,
 p+=n;o+='%d\n'%len(d)
open('/output/'+f[:-2]+'out','w').write(o)
