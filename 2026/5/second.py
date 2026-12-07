import re

file = open("../inputs/5.txt")
buttons_string = file.readline()
instructions = re.findall(r"\[([^]]+)]", buttons_string)
print(instructions)

def actual_code():
    new_option = 0
    if not any(operator in instruction for operator in operators):
        new_option = str(option) + str(instruction)
    #  print("+ detected")
    #   print("new option: " + str(new_option))
    elif "*" in instruction:
        new_option = int(option) * int(instruction.strip("*"))
        # print("* detected")
        # print("new option: " + str(new_option))
    elif "/" in instruction:
        new_option = int(int(option) / int(instruction.strip("/")))
        # print("/ detected divide by: " + instruction.strip("/"))
        # print("old option: " + str(option) + " new option: " + str(new_option))
    elif "->" in instruction:
        new_option = ""
        for c, char in enumerate(instruction):
            if char == "-":
                find = instruction[0:(c)]
                replace_with = instruction[(c + 2):]
        for char in str(option):
            if char == find:
                new_option += replace_with
            else:
                new_option += char
        # print("-> detected")
        # print("turning: " + find + " into: " + replace_with)
    elif instruction == "oct":
        new_option = str(oct(int(option)))[2:]
        # print("oct detected")
    elif instruction == "bksp":
        new_option = str(option)[:-1]
        # print("backspace detected")
        if new_option == "":
            new_option = 0
        # print("old option: " + str(option) + " new option:" + str(new_option))
    else:
        print("Unknown Instruction")
    return new_option

current_options = [0]
operators = ["*", "/", "o", "b", "->"]
results = set()
old_results = set()
results.add(0)
i = 0

while current_options:
    print("NEW LOOP PASS: " + str(i))
    old_results = results.copy()
    new_options = set()
    for option in current_options:
        for instruction in instructions:
            new_option = actual_code()
            if int(new_option) <= 9999:
                new_options.add(int(new_option))
                results.add(int(new_option))
    print(results - old_results)
    if results - old_results == set():
        break
    current_options = new_options.copy()
    options_to_remove = set()
    i += 1
results_array = list(results.copy())
results_array = sorted(results_array)
result = 0
for num in results:
    result += num
print("result= " + str(result))
