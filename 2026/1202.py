f = open("1202-data", 'r')
file_lines = f.read().splitlines()
line = file_lines[0]

map = {
    "r":{"o": 1, "y": 2, "g": 3, "b": 4, "v": 5},
    "o":{"r": 5, "y": 1, "g": 2, "b": 3, "v": 4},
    "y":{"o": 5, "r": 4, "g": 1, "b": 2, "v": 3},
    "g":{"o": 4, "y": 5, "r": 3, "b": 1, "v": 2},
    "b":{"o": 3, "y": 4, "g": 5, "r": 2, "v": 1},
    "v":{"o": 2, "y": 3, "g": 4, "b": 5, "r": 1}
}

answer = 0
position = "r"
for char in line:
    if char == position:
        answer += 6
        continue

    print(answer)
    answer += map[position][char]
    position = char

print(answer)