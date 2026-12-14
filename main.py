from bisect import*
from glob import*
from itertools import*
p,=glob('/input/*')
a=map(int,open(p).read().split())
next(a)
w=open('/output'+p[6:-3]+'.out','w').write
for n in a:
 t=[]
 for x in islice(a,n):i=bisect(t,x-1);t[i:i+1]=x,
 w(f'{len(t)}\n')
