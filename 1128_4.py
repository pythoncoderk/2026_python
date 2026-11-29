n = int(input())
s = input()
l = []
for i in s:
    if i == "A":
        l.append("Alpha")
    elif i == "B":
        l.append("Bravo")
    elif i == "C":
        l.append("Charlie")
print(*l)