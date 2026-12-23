#!/usr/bin/env python3
"""Exact finite certificates for the Sauer construction.

Run using Python 3.10 or later. The projection search uses one fixed
seven-label host, and keeps the actual label of every vertex.
"""
from collections import Counter, deque
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product

def components(adj, vertices):
 unseen=set(vertices)
 while unseen:
  queue=[unseen.pop()]
  for u in queue:
   for w in adj[u]:
    if w in unseen:
     unseen.remove(w);queue.append(w)
  yield set(queue)

def blocks(adj):
 def split(C):
  if len(C)<3:return
  for v in sorted(C):
   pieces=list(components(adj,C-{v}))
   if len(pieces)>1:
    for P in pieces:yield from split(P|{v})
    return
  yield C
 for C in components(adj,range(len(adj))):
  yield from split(C)

def label_neighbours():
 rows=[set() for _ in range(7)]
 edges=[(i,(i+1)%5) for i in range(5)]
 edges += [(5,i) for i in (0,1,2,4)] + [(6,i) for i in (0,1,3)]
 for i,j in edges:
  rows[i].add(j);rows[j].add(i)
 return tuple(tuple(sorted(row)) for row in rows)

LABELS=label_neighbours()

def defect_graph(word,parent):
 adj=[[] for _ in word]
 for a in range(len(word)):
  for b in range(a):
   if parent[a]!=b and word[b] in LABELS[word[a]]:
    adj[a].append(b);adj[b].append(a)
 return adj

def obstruction(word,parent):
 for B in blocks(defect_graph(word,parent)):
  C=Counter(word[v] for v in B)
  if len(C)>3:return True
  if len(C)==3:
   degrees={i:sum(j in LABELS[i] for j in C) for i in C}
   if sorted(degrees.values())!=[1,1,2]:return True
   if all(C[i]>1 for i in C if degrees[i]==1):return True
  for i in C:
   if C[i]<3:continue
   for j in C:
    if C[j]<3 or j not in LABELS[i]:continue
    if all(v in B or word[v] not in LABELS[i]+LABELS[j] for v in range(len(word))):
     return True
 return False

def label_paths(V):
 return tuple((i,j,k) for i,j,k in product(V,repeat=3)
              if i!=k and j in LABELS[i] and k in LABELS[j] and k not in LABELS[i])

@lru_cache(maxsize=None)
def active_sets(V):
 X=(1,1,1,1,1,0,0);Y=(1,1,1,2,1,1,1)
 sets=[set(S) for k in range(len(V)+1) for S in combinations(V,k)]
 optimal=[]
 for S in sets:
  if all(j in LABELS[i] for i,j in combinations(S,2)):
   x=sum(X[i] for i in S); y=sum(Y[i] for i in S)
   assert x<=2 and (len(V)==5 or y<=3)
   if x==2 and (len(V)==5 or y==3):optimal.append(S)
 assert len(optimal)==(5 if len(V)==5 else 6)
 traces=[S for S in sets if S and not any(C<=S for C in optimal)]
 assert len(traces)==(10 if len(V)==5 else 56)
 return traces

def label_checks():
 cliques=[S for k in range(8) for S in combinations(range(7),k)
          if all(v in LABELS[u] for u,v in combinations(S,2))]
 def weight(S):
  return (sum(v<5 for v in S),len(S)+(3 in S))
 assert tuple(map(max,zip(*(weight(S) for S in cliques))))==(2,3)
 assert (3,4) in cliques and weight((3,4))==(2,3)
 for a in range(7):
  for b in LABELS[a]:
   assert sum(c not in LABELS[a]+LABELS[b] for c in range(7))<=1
 for V in (tuple(range(5)),tuple(range(7))):
  paths=label_paths(V)
  assert len(paths)==(10 if len(V)==5 else 36)
  assert all(any(i in A and j not in A and k not in A for i,j,k in paths)
             for A in active_sets(V))
 print('Label checks: clique weights and ordinary path patterns pass.',flush=True)

@lru_cache(maxsize=None)
def frontier(parent):
 # Identical connected prefixes can be reused between different trees.
 if len(parent)==1:return tuple((i,) for i in range(7))
 output=[]
 for word in frontier(parent[:-1]):
  for i in LABELS[word[parent[-1]]]:
   extended=word+(i,)
   if not obstruction(extended,parent):output.append(extended)
 return tuple(output)

def explore(parent):
 parent=tuple(parent)
 return [len(frontier(parent[:k])) for k in range(1,len(parent)+1)],frontier(parent)

def sibling(T):
 return any(sum(len(T[w])==1 for w in row)>=2 for row in T)

def short_arms(T,a):
 for v in T[a]:
  if len(T[v])==1:yield (v,)
  elif len(T[v])==2:
   u=next(w for w in T[v] if w!=a)
   if len(T[u])==1:yield (v,u)

def distant_star(T):
 # Can one leaf deletion leave at most one branching vertex?
 branch=[v for v,row in enumerate(T) if len(row)>=3]
 return len(branch)<=1 or (len(branch)==2 and
        any(len(T[v])==3 and any(len(T[w])==1 for w in T[v]) for v in branch))

def two_arms(T):
 return any(sum(len(A)==2 for A in short_arms(T,v))>=2 for v in range(len(T)))

def forest_code(T,vertices,labels):
 vertices=set(vertices)
 def rooted(v,parent):
  children=(rooted(w,v) for w in T[v] if w!=parent and w in vertices)
  return labels[v],tuple(sorted(children))
 return tuple(sorted(min(rooted(v,-1) for v in C)
                     for C in components(T,vertices)))

def tree_code(T):
 return forest_code(T,range(len(T)),(0,)*len(T))

def from_parent(P):
 T=[[] for _ in P]
 for a,p in enumerate(P[1:],1):
  T[p].append(a);T[a].append(p)
 return T

def append_path(P,v,length):
 for _ in range(length):
  P.append(v)
  v=len(P)-1

def spider(lengths):
 P=[-1]
 for length in lengths:append_path(P,0,length)
 return tuple(P)

def eccentricity(T,u):
 Q=[(u,-1,0)]
 for v,p,d in Q:
  Q.extend((w,v,d+1) for w in T[v] if w!=p)
 return max(d for _,_,d in Q)

def catalog():
 visited=[]; survived=[]; retained=[]
 for d in range(5,11):
  Q=deque([(-1,)+tuple(range(d))]);seen=set()
  m=k=0
  while Q:
   P=Q.popleft()
   T=from_parent(P)
   code=tree_code(T)
   if code in seen:continue
   seen.add(code)
   assert not sibling(T) and max(map(len,T))<=4
   if not frontier(P):continue
   m+=1
   if not (distant_star(T) or two_arms(T)):
    k+=1
    yield d,T,P
   for u,N in enumerate(T):
    if not 2<=len(N)<4:continue
    shortest=2 if any(len(T[v])==1 for v in N) else 1
    for length in range(shortest,d-eccentricity(T,u)+1):
     extended=list(P)
     append_path(extended,u,length)
     Q.append(tuple(extended))
  visited.append(len(seen));survived.append(m);retained.append(k)
 assert visited==[15,100,193,290,55,15],visited
 assert survived==[14,49,37,34,4,1],survived
 assert retained==[0,3,4,4,0,0],retained
 print('Diameter-spine catalogue, retained unlabelled trees:',retained,flush=True)

def symbolic_matching():
 # Three types per column: root, even deep, odd deep.
 roots=tuple(range(0,12,3))
 marker=12
 vertices=range(13)
 unique={*roots,marker}
 def label(u):return 2*(u//3)+(u%3==2)
 def mandatory(u,v):
  if u==v:return False
  if marker in (u,v):return u in roots or v in roots
  return (u//3!=v//3 and (u not in roots or v not in roots)
          and (label(u)-label(v))%8 in (1,4,7))
 def optional(u,v):
  return u!=marker and v!=marker and u//3==v//3 and label(u)!=label(v)
 def possible(u,v):return mandatory(u,v) or optional(u,v)
 pairs=list(combinations(vertices,2))
 assert (sum(mandatory(*E) for E in pairs),sum(optional(*E) for E in pairs))==(20,8)
 assert not any(all(possible(*E) for E in combinations(S,2))
                for S in combinations(vertices,3))
 for r in roots:
  x,y=r+1,r+2
  C={r,x,y}
  W={v for v in vertices if v not in C and not mandatory(v,x) and not mandatory(v,y)}
  assert marker in W
  assert sum(possible(v,marker) for v in W-{marker})<=1
  assert not any(possible(u,v) for u,v in combinations(W-{marker},2))
  assert {(u,v) for u in W for v in C if possible(u,v)}=={(marker,r)}
  assert all(any(mandatory(v,z) for z in roots if z!=r) for v in (x,y))
 for S in product(*((r+1,r+2) for r in roots)):
  assert any(mandatory(u,v) for u,v in combinations(S,2))
 edges=[E for E in pairs if possible(*E)]
 def compatible(E,F):
  return not any(mandatory(u,v) or (u==v and u in unique) for u in E for v in F)
 compatible_pairs=sum(compatible(E,F) for E,F in combinations_with_replacement(edges,2))
 triples=0
 for chosen in combinations_with_replacement(edges,3):
  if all(compatible(E,F) for E,F in combinations(chosen,2)):
   deep=[u//3 for u,v in chosen if optional(u,v) and u not in unique and v not in unique]
   assert len(deep)>len(set(deep)),chosen
   triples+=1
 return triples,compatible_pairs

def final_cases():
 yield from catalog()

def planted(G,R,word):
 assert len(R)==len(word)
 H=[{j for j,v in enumerate(R) if v in G[u]} for u in R]
 assert all(word[v] in LABELS[word[u]] for u,row in enumerate(H) for v in row)
 return H,word

def regular_data(P,V):
 R=tuple(range(2,len(P)))
 G=list(map(set,from_parent(P)))
 assert G[0]=={1} and G[1]=={0,2}
 parity={2:0}
 for u in R[1:]:parity[u]=1-parity[P[u]]
 menu=[planted(G,R,tuple((a,b)[parity[u]] for u in R))
       for a in V for b in LABELS[a] if b in V]
 return G,R,parity,menu

def ordinary_menu(P,V):
 G,R,parity,menu=regular_data(P,V)
 return menu+[planted(G,R,tuple(a if u==2 else b if parity[u] else c for u in R))
              for a,b,c in label_paths(V)]

# Data are (deleted vertex, leaf, role order, label words).
FORKS = {
 (-1, 0, 1, 2, 3, 4, 5, 2, 3, 4): [
  (2, 7, (1, 3, 0, 4, 8, 5, 9, 6), '22313001 00141334 33242004'),
 ],
 (-1, 0, 1, 2, 3, 4, 5, 6, 2, 3, 5): [
  (2, 8, (1, 3, 0, 4, 9, 5, 6, 10, 7), '243031001 021314334 034241221'),
  (1, 0, (2, 3, 8, 4, 9, 5, 6, 10, 7), '211661661 011223221 322110112'),
 ],
}

@lru_cache(maxsize=1)
def relabellings():
 edges=tuple((i,j) for i in range(7) for j in LABELS[i] if i<j)
 images=tuple(p for p in permutations(range(7))
              if all(p[j] in LABELS[p[i]] for i,j in edges))
 assert len(images)==6
 return images


def mixed_menu(P,data,V):
 G,_,_,menu=regular_data(P,V)
 N=len(P)
 marked=[]
 for a,b,R,words in data:
  assert a!=b and G[b]=={a} and set(R)==set(range(N))-{a,b} and len(R)==N-2
  labels={tuple(p[int(c)] for c in raw)
          for raw in words.split() for p in relabellings()}
  labels|={tuple((c+d)%5 for c in word)
           for word in labels if max(word)<5 for d in range(1,5)}
  for word in sorted(w for w in labels if set(w)<=set(V)):
   menu.append(planted(G,R,word))
   marked.append(({c for u,c in zip(R,word) if u in G[a]},
                  {c for u,c in zip(R,word) if u not in G[a]}))
 assert all(any(X<=S and not Y&S for X,Y in marked) for S in active_sets(V))
 return menu

def group_menu(group,V):
 return [pattern for P in group
         for pattern in (mixed_menu(P,FORKS[P],V) if P in FORKS else ordinary_menu(P,V))]

def contains_tree(T,k,code):
 labels=(0,)*len(T)
 return any(forest_code(T,B,labels)==code for B in combinations(range(len(T)),k))

def minimal_trees(group):
 trees={P:from_parent(P) for P in group}
 codes={P:tree_code(T) for P,T in trees.items()}
 for P,T in trees.items():
  if not any(contains_tree(T,len(Q),codes[Q]) for Q in group if len(Q)<len(P)):
   yield P

def component_signature(G,vertices,labels):
 return tuple(sorted((labels[v],len(C))
                     for C in components(G,vertices) for v in C))

def planting_signatures(menu):
 signatures=set()
 for H,labels in menu:
  D=[{v for v,c in enumerate(labels) if c in LABELS[labels[u]] and v not in N}
     for u,N in enumerate(H)]
  for C in blocks(D):
   for k in range(3,len(C)+1):
    for B in combinations(sorted(C),k):
     signatures.add(component_signature(H,B,labels))
 return signatures

def projection_check(P,V,menu):
 G=list(map(set,from_parent(P)))
 N=len(P)
 A=tuple(tuple(v for v in LABELS[u] if v in V) for u in V)
 signatures=planting_signatures(menu)
 @lru_cache(maxsize=100000)
 def matches(B,labels):
  return component_signature(G,B,dict(zip(B,labels))) in signatures
 # A missing signature rules out an induced fit in all extensions.
 seen=0
 def survives(w):
  nonlocal seen
  seen+=1
  for block in blocks(defect_graph(w,P)):
   B=tuple(sorted(block))
   if not matches(B,tuple(w[u] for u in B)):
    return False
  if len(w)==N:return True
  return any(survives(w+(c,)) for c in A[w[P[len(w)]]])
 assert not any(survives((start,)) for start in V)
 return seen,len(menu)

def main():
 label_checks()
 for P in ((-1,)+tuple(range(11)),spider((2,3,3,3))):
  counts,states=explore(P)
  assert not states
  print('Excluded subtree prefix counts:',counts,flush=True)
 assert symbolic_matching()==(16,104)
 print('Four-column check: triangle-free; exterior rule; no stable transversal; compatible triples and pairs:',
       (16,104),flush=True)
 groups=[[],[],[]]
 counts={d:[0,0,0] for d in range(5,11)}
 fork_codes={tree_code(from_parent(Q)):Q for Q in FORKS}
 for d,T,P in final_cases():
  assert len(T[0])==1 and len(T[1])==2
  key=fork_codes.get(tree_code(T))
  i=0 if key is not None else 1 if d in (6,7) else 2
  assert i!=2 or d==8
  groups[i].append(P if key is None else key)
  counts[d][0]+=1;counts[d][1+(i==0)]+=1
 assert list(map(len,groups))==[2,5,4] and set(groups[0])==set(FORKS)
 V=tuple(range(7))
 common=(-1,0,1,2,3,4,5,6,7,3,5)
 code=tree_code(from_parent(common))
 assert all(contains_tree(from_parent(P),len(common),code) for P in groups[2])
 targets=[tuple(minimal_trees(g)) for g in groups[:2]]+[(common,)]
 expected=[([35287,36211],116),([47827,53353],300),([51295],240)]
 for group,checked,(prefixes,patterns) in zip(groups,targets,expected):
  menu=group_menu(group,V)
  assert group_menu(group,V[:5])==[(H,w) for H,w in menu if max(w)<5]
  seen=[projection_check(P,V,menu)[0] for P in checked]
  assert sorted(seen)==prefixes and len(menu)==patterns,(seen,len(menu))
  print('Group passed: projected prefixes',seen,'patterns',len(menu),flush=True)
 assert tuple(map(sum,zip(*counts.values())))==(11,9,2),counts
 print('Unlabelled tree counts (total, ordinary, enhanced):',counts)
 print('ALL FINITE CHECKS PASSED.',flush=True)

if __name__=='__main__':
 if not __debug__:raise SystemExit('Run without -O to enable assertions.')
 main()
