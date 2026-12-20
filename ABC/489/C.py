# fmt: off
from collections import *
from itertools import *
import bisect, copy, heapq, math,  string, queue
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

N, Q = LI()
LR = [LI() for _ in range(N)]
SE = [LI() for _ in range(Q)]

ls = []

for l, r in LR:
    ls.append((l, 1, 1, -1))
    ls.append((r, -1, 1, -1))

for i in range(Q):
    s, e = SE[i]
    ls.append((s, 1, 1, i))
    ls.append((e, -1, -1, i))

st = 0
ed = 0
ls = sorted(ls)
ans = [0] * Q

for i in range(len(ls)):
    lsi = ls[i]
    if lsi[1] == 1:
        if lsi[3] == -1:
            st += 1
        else:
            ans[lsi[3]] += ed
    else:
        if lsi[3] == -1:
            ed += 1
        else:
            ans[lsi[3]] += N - st

for a in ans:
    print(a)
