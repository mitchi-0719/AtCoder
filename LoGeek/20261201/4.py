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

R, C = LI()
B = []
bomb = []

for i in range(R):
    s = list(SI())
    for j, b in enumerate(s):
        if b not in (".", "#"):
            bomb.append((i, j, int(b)))
    B.append(s)


def dist(i1, j1, i2, j2, d):
    return d >= abs(i1 - i2) + abs(j1 - j2)


for i in range(R):
    for j in range(C):
        if B[i][j] == "#":
            for bi, bj, d in bomb:
                if dist(i, j, bi, bj, d):
                    break
            else:
                print("#", end="")
                continue
        print(".", end="")
    print()
