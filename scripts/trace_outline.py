import sys,struct,numpy as np
def load(p):
    d=open(p,'rb').read(); n=struct.unpack('<I',d[80:84])[0]
    T=np.frombuffer(d,dtype=np.dtype([('n','<3f4'),('v','<9f4'),('a','<u2')]),offset=84,count=n)['v'].reshape(-1,3,3).astype(float)
    return T-T.reshape(-1,3).min(0)
def section(T,z):
    S=[]
    for t in T:
        s=t[:,2]>z
        if s.all() or not s.any(): continue
        q=[]
        for i in range(3):
            a,b=t[i],t[(i+1)%3]
            if (a[2]>z)!=(b[2]>z): u=(z-a[2])/(b[2]-a[2]); q.append((a+u*(b-a))[:2])
        S.append(q)
    return np.array(S)
def loops(S,tol=3):
    from collections import defaultdict
    k=lambda p:(round(p[0],2),round(p[1],2)); G=defaultdict(list)
    for a,b in S:
        a,b=k(a),k(b)
        if a!=b: G[a].append(b); G[b].append(a)
    out=[]
    while G:
        s=next(iter(G)); L=[s]; c=s
        while G.get(c):
            n=G[c].pop(); G[n].remove(c) if c in G[n] else None
            if not G[c]: del G[c]
            if n in G and not G[n]: del G[n]
            c=n
            if c==s: break
            L.append(c)
        out.append(L)
        G={a:b for a,b in G.items() if b}; G=defaultdict(list,G)
    return out
def simp(L):
    P=[np.array(p) for p in L]; o=[]
    for i,p in enumerate(P):
        a,b=P[i-1],P[(i+1)%len(P)]; 
        if abs(np.cross(p-a,b-p))>.02*np.linalg.norm(b-a): o.append(tuple(np.round(p,2)))
    return o
area=lambda L:.5*sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(L,L[1:]+L[:1]))
if __name__=='__main__':
  T=load(sys.argv[1])
  for z in (.3,2,6,9,9.9,10.2,12,13.3):
    Ls=sorted(loops(section(T,z)),key=lambda L:-abs(area(L)))[:4]
    print('z',z)
    for L in Ls:
        s=simp(L); xy=np.array(L)
        print('   area %.0f bbox %s n %d'%(area(L),(xy.min(0).round(1).tolist(),xy.max(0).round(1).tolist()),len(s)), [(float(a),float(b)) for a,b in s] if (z in(2,13.3) and len(s)<70) else '')
