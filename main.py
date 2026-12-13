import os
e=os.environ.get
I=e('MAKEFUN_INPUT_DIR','/input')
O=e('MAKEFUN_OUTPUT_DIR','/output')
n=os.listdir(I)[0]
D=open(I+'/'+n).read().splitlines()
t=int(D[0])
p=1
o=[]
for _ in range(t):
 R,C=map(int,D[p].split());p+=1
 g='#'.join(D[p:p+R]);p+=R
 s=g.find('S');e=g.find('E')
 q=[s];v={s:0};j=0
 while j<len(q):
  x=q[j];j+=1
  if x==e:break
  for y in(x-1,x+1,x-C-1,x+C+1):
   if 0<=y<len(g) and y not in v and g[y]!='#':
    v[y]=v[x]+1;q.append(y)
 o.append(str(v.get(e,-1)))
os.makedirs(O,exist_ok=1)
open(O+'/'+n[:-3]+'.out','w').write('\n'.join(o)+'\n')
