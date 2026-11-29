n, m = map(int, input().split())

l = []
for i in range(n):
    l.append(input())

f = False
count2 = 0
for i in range(n):
    o = 0
    x = 0
    for j in range(m):
        if l[i][j] == "x":
            x += 1
        else:
            o += 1
    if x == m:
        f = True
        count2 = i + 1

d = False
count3 = 0
for i in range(m):
    oo = 0
    xx = 0
    for j in range(n):
        if l[j][i] == "x":
            xx += 1
        else:
            oo += 1
    if xx == n:
        d = True
        count3 = i + 1

if f:
    print(f"Faucet {count2}")

if d:
    print(f"Drain {count3}")


