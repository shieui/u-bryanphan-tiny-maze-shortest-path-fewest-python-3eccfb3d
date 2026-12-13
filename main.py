import os
E=os.getenv
i=E('MAKEFUN_INPUT_DIR','/input');o=E('MAKEFUN_OUTPUT_DIR','/output');n,=os.listdir(i)
t=open(i+'/'+n,'rb').read().split()[1:];a=''
while t:
 r,w=map(int,t[:2]);w+=1;h=b'#'*w
 g=[*h,*b'#'.join(t[2:r+2]),*h];del t[:r+2]
 f={g.index(83)};e=g.index(69);d=0
 while f and e not in f:
  d+=1
  for p in f:g[p]=35
  f={p+x for p in f for x in(1,-1,w,-w)if g[p+x]-35}
 a+=f'{d if f else-1}\n'
open(o+'/'+n[:-2]+'out','w').write(a)