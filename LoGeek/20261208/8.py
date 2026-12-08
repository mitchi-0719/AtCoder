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
def LI(): return list(map(int, sys.stdin.readline().rstrip().split())) # 数値リスト
def SI(): return sys.stdin.readline().rstrip() # 文字列
def LS(): return list(sys.stdin.readline().rstrip().split()) # 文字列リスト
def DL(init, n, m): return [[init for _ in range(m)] for __ in range(n)]
def yes_no(b): return yes if b else no
def sigma(n): return (n * (n + 1)) // 2


dir8 = [(-1,-1), (0, -1), (1, -1), (1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0)]
dir4 = [(0, -1), (1, 0),(0, 1), (-1, 0)]
# fmt: on


def solve():
    N, M, X, Y = LI()
    X -= 1
    Y -= 1
    G = [SortedList() for _ in range(N)]
    for __ in range(M):
        u, v = LI()
        G[u - 1].add(v - 1)
        G[v - 1].add(u - 1)

    def dfs(cur, visit, path):
        visit[cur] = True
        path.append(cur)
        if cur == Y:
            print(*[p + 1 for p in path])
            return

        for nex in G[cur]:
            if visit[nex]:
                continue

            dfs(nex, visit, path)
        path.pop()

    dfs(X, [False] * N, [])


T = I()
for _ in range(T):
    solve()
