# fmt: off
from collections import *
from itertools import *
import bisect, copy, heapq, math, numpy, string, queue
from sortedcontainers import *
from functools import lru_cache
import sys
from pprint import pprint

sys.setrecursionlimit(10**7)
yes = "Yes"
no = "No"
mod = 998244353
inf = float("inf")

def I(): return int(sys.stdin.readline().rstrip()) # 数値
def F(): return float(sys.stdin.readline().rstrip()) # 小数値
def SI(): return sys.stdin.readline().rstrip() # 文字列
def LI(): return list(map(int, sys.stdin.readline().rstrip().split())) # 数値リスト
def LF(): return list(map(float, sys.stdin.readline().rstrip().split())) # 小数値リスト
def LS(): return list(sys.stdin.readline().rstrip().split()) # 文字列リスト
def DL(init, n, m): return [[init for _ in range(m)] for __ in range(n)]
def yes_no(b): return yes if b else no
def sigma(n): return (n * (n + 1)) // 2


dir8 = [(-1,-1), (0, -1), (1, -1), (1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0)]
dir4 = [(0, -1), (1, 0),(0, 1), (-1, 0)]
# fmt: on

N = I()
A = LI()
G = [[] for _ in range(N)]

for _ in range(N - 1):
    u, v = LI()
    u -= 1
    v -= 1
    G[u].append(v)
    G[v].append(u)

ans = [""] * N


def dfs(cur, parent, dist, s, d):
    d[A[cur]] += 1
    s.add(A[cur])
    ans[cur] = yes_no(dist != len(s))
    for nex in G[cur]:
        if nex == parent:
            continue

        dfs(nex, cur, dist + 1, s, d)

    d[A[cur]] -= 1
    if d[A[cur]] == 0:
        s.remove(A[cur])


dfs(0, -1, 1, set(), defaultdict(int))

for a in ans:
    print(a)
