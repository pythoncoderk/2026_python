from operator import index

n, m = map(int, input().split())
l = list(map(int, input().split()))


for i in range(m):
    x, y = map(int, input().split())
    z = l.index(x)
    l[z] = y

l.sort()
print(*l)