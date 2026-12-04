f = open("1202-data", 'r')
file_lines = f.read().splitlines()
line = file_lines[0]

# r 0, o 1, y 2, g 3, b 4, v 5, r 6

path = {
    "r": 6,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}

sorted_line = sorted(line, key=lambda x: path[x], reverse=True)
unique_list = list(dict.fromkeys(sorted_line))

position = "r"
answer = 0
for item in unique_list:
    answer += path[item] - path[position] + 6
    answer += (sorted_line.count(item)-1) * 6
    position = item

print(answer)