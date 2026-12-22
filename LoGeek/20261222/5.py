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
mod = 10**9+7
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

N, M, Q = LI()
g = [set() for _ in range(N + 1)]
g_all = [False for _ in range(N + 1)]

for _ in range(Q):
    [t, *query] = LI()

    if t == 1:
        X, Y = query
        g[X].add(Y)
    elif t == 2:
        X = query[0]
        g_all[X] = True
    else:
        X, Y = query
        print(yes_no(g_all[X] or Y in g[X]))
