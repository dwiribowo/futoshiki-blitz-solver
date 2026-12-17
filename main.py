import os
def solve(n,g,cs):
 L=[[]for _ in[0]*n*n];G=[[]for _ in[0]*n*n]
 for a,b,c,d in cs:L[a*n+b]+=[c*n+d];G[c*n+d]+=[a*n+b]
 R=[0]*n;C=[0]*n;E=[]
 for i,v in enumerate(g):
  if v:R[i//n]|=1<<v;C[i%n]|=1<<v
  else:E+=i,
 def bt():
  b=-1;bc=bn=99
  for i in E:
   if g[i]:continue
   r,c=i//n,i%n;m=0
   for v in range(1,n+1):
    if(R[r]|C[c])>>v&1:continue
    if any(g[j]and v>=g[j]for j in L[i])or any(g[j]and v<=g[j]for j in G[i]):continue
    m|=1<<v
   k=m.bit_count()
   if not k:return 0
   if k<bn:b,bc,bn=i,m,k
   if k<2:break
  if b<0:return 1
  r,c=b//n,b%n
  for v in range(1,n+1):
   if bc>>v&1:
    g[b]=v;R[r]|=1<<v;C[c]|=1<<v
    if bt():return 1
    g[b]=0;R[r]^=1<<v;C[c]^=1<<v
  return 0
 bt();return g
def run(s):
 a=list(map(int,s.split()));o=[];p=1
 for _ in range(a[0]if a else 0):
  n,k=a[p],a[p+1];p+=2;g=a[p:p+n*n];p+=n*n
  cs=[a[p+i:p+i+4]for i in range(0,4*k,4)];p+=4*k
  g=solve(n,g,cs)
  o+=[" ".join(map(str,g[r*n:r*n+n]))for r in range(n)]
 return"\n".join(o)+"\n"
I=os.getenv("MAKEFUN_INPUT_DIR","/input");O=os.getenv("MAKEFUN_OUTPUT_DIR","/output")
os.makedirs(O,exist_ok=True)
for f in os.listdir(I):
 if f.endswith(".in"):open(O+"/"+f[:-3]+".out","w").write(run(open(I+"/"+f).read()))
