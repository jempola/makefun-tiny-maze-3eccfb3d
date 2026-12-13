from glob import*
f,=glob('/input/*')
t=open(f).read().split();o='';i=1
while t[i:]:
 r,w=map(int,t[i:i+2]);i+=2;w+=1;g='#'*w+'#'.join(t[i:i+r])+'#'*w;i+=r;q={g.find('S')};v=q;d=0;e=g.find('E')
 while q and e not in q:q={x+y for x in q for y in(1,-1,w,-w)if g[x+y]>'#'}-v;v|=q;d+=1
 o+=f'{(e in q)*d or-1}\n'
open('/output/'+f[7:-2]+'out','w').write(o)