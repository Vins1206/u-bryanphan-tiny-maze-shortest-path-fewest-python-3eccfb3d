import os
g=os.getenv
a=g('MAKEFUN_INPUT_DIR','/input')
f,=os.listdir(a)
L=open(a+'/'+f).read().split()[1:]
h=open(g('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w').write
while L:
 r,c=map(int,L[:2]);w=c+1;s='#'.join(L[2:r+2])+'#'*w;del L[:r+2]
 q={s.find('S')};e=s.find('E');v=q;d=0
 while q and e not in q:
  q={i+j for i in q for j in(1,-1,w,-w)if s[i+j]>'#'}-v;v|=q;d+=1
 h(f"{d if q else-1}\n")
