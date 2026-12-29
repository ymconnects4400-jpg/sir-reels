# Finds lines said twice and long pauses. python3 retakes.py <workdir>/words.json   Suggestions only: a person decides.
import json,re,sys
from difflib import SequenceMatcher as M
W=[(w[0],w[1],w[2].strip()) for s in json.load(open(sys.argv[1],encoding='utf-8')) for w in s['w'] if w[2].strip()]
n=[re.sub(r'[^\w\u0900-\u097F]','',w[2]).lower() for w in W]; found=[]; i=0
while i<len(W)-3:
    best=None
    for j in range(i+1,len(W)-1):
        if W[j][0]-W[i][0]>12: break
        for k in (6,5,4,3):
            if j>=i+k and j+k<=len(W) and M(None,' '.join(n[i:i+k]),' '.join(n[j:j+k])).ratio()>=.85: best=(k,j); break
        if best: break
    if best: k,j=best; found.append((i,j,k)); i+=k
    else: i+=1
t=lambda a,b:' '.join(w[2] for w in W[a:b])
for i,j,k in found: print(f'said twice?  {W[i][0]:.2f}s "{t(i,i+k)}"  and again at  {W[j][0]:.2f}s "{t(j,j+k)}"')
for a,b in zip(W,W[1:]):
    if b[0]-a[1]>1: print(f'long pause   {a[1]:.2f}s to {b[0]:.2f}s ({b[0]-a[1]:.1f}s) after "{a[2]}"')
if not found: print('no repeated lines found (read the transcript as well)')
