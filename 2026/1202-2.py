f = open("1202-data", 'r')
file_lines = f.read().splitlines()
line = file_lines[0]

# r 0, o 1, y 2, g 3, b 4, v 5, r 6

path = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}



answer = 0
position = "r"
for char in line:
    value = path[char] - path[position]
    if value <= 0:
        answer += (value + 6)
    else:
        answer += value

    position = char

print(answer)