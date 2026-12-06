file=open("../inputs/2.txt")
print(file)
results = []
color_to_remainder = {
    "r":0,
    "o":1,
    "y":2,
    "g":3,
    "b":4,
    "v":5
}
furthest_colors = {
    "r":"rvbgyo",
    "o":"orvbgy",
    "y":"yorvbg",
    "g":"gyorvb",
    "b":"bgyorv",
    "v":"vbgyor"
}
for line in file:

    program = line.strip("\n")
    traveled = 0
    sorted_colors = []
    program_commands = []
    for char in program:
        program_commands.append(char)
    current_color = "r"
    while program_commands:
        for char in furthest_colors[current_color]:
            print("current color: " + current_color)
            if char in program_commands:
                print("testing char: " + char)
                program_commands.pop(program_commands.index(char))
                current_color = char
                sorted_colors.append(char)
                print("sorted_colors: " + str(sorted_colors))
                break


    for color in sorted_colors:
        print("traveled: " + str(traveled))
        remainder = color_to_remainder[color]
        print("remainder:" + str(remainder))
        travel = remainder - traveled % 6
        print("travel: " + str(travel))
        if travel <= 0:
            travel = 6 + travel
        print("actual travel: " + str(travel))
        traveled += travel
        print("___________________________________________")
    print("RESULT: " + str(traveled))
    results.append(traveled)

print("RESULTS: " + str(results))