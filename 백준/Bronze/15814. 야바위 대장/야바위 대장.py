import sys
def input(): return sys.stdin.readline().rstrip()
t=list(input())
for i in range(int(input())):
    q,w=map(int,input().split())
    t[q],t[w]=t[w],t[q]
print(''.join(t))