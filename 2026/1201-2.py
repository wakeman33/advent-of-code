
f = open("1201-data", 'r')
file_lines = f.read().splitlines()

items = list(map(int, file_lines))
items.sort()

high = []
for item in set(items):
    count = items.count(item)
    if len(high) < 3:
        high.append((item, count))
    else:
        high = sorted(high, key=lambda x: x[1])
        print(high)
        if high[-1][1] > count:
            high.pop()
            high.append((item, count))
print(high)

x = 1
for item in high:
    x *= item[0]

print(x)