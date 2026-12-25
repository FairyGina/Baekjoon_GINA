import sys
def input(): return sys.stdin.readline().rstrip()

ans=[]
while True:
    arr=list(map(int,input().split()))
    s=arr[0]
    if s==0:
        break
    for i in arr:
        if i!=s:
            ans.append(i)
            ans.append(' ')
            s=i
    ans.append('$\n')
ans.append('')
print(''.join(map(str,ans)))