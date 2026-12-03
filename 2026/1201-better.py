import math

f = open("1201-exdata", 'r')
file_lines = f.read().splitlines()

items = list(map(int, file_lines))

counts = [(item, items.count(item)) for item in list(dict.fromkeys(items))]
sorted_counts = sorted(counts, key=lambda x: x[1], reverse=True)

x = [item[0] for item in sorted_counts[0:3]]
print(math.prod(x))