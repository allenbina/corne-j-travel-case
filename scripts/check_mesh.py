import sys,zipfile,re,numpy as np
from collections import Counter
import xml.etree.ElementTree as ET
for p in sys.argv[1:]:
    z=zipfile.ZipFile(p); print(p, 'zip ok' if z.testzip() is None else 'BAD')
    for f in z.namelist():
        if not f.endswith('.model'): continue
        r=ET.fromstring(z.read(f)); 
        for o in r.iter():
            if not o.tag.endswith('}object'): continue
            V=np.array([[float(v.get(k)) for k in 'xyz'] for v in o.iter() if v.tag.endswith('}vertex')])
            T=np.array([[int(t.get(k)) for k in('v1','v2','v3')] for t in o.iter() if t.tag.endswith('}triangle')])
            if len(V)==0: continue
            E=Counter(); 
            for a,b,c in T:
                for e in((a,b),(b,c),(c,a)): E[e]+=1
            bad=sum(1 for (a,b),n in E.items() if E.get((b,a),0)!=n)
            vol=np.einsum('ij,ij->i',V[T[:,0]],np.cross(V[T[:,1]],V[T[:,2]])).sum()/6000
            print('  ',o.get('id'),o.get('name'),'size',np.ptp(V,axis=0).round(1),'cm3 %.1f'%vol,'open edges',bad)
