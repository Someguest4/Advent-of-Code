import re
file = open("../inputs/5.txt")
buttons_string = file.readline()
instructions = re.findall(r"\[([^]]+)]", buttons_string)
print(instructions)
current_options = [0]
operators = ["*","/","o","b","->"]
results = set()
results.add(0)
for i in range(3):
    print("NEW LOOP PASS: " + str(i))
    print("options are: " + str(current_options))
    print("\n")
    new_options = set()
    for option in current_options:
        print("next option: ", option)
        print()
        for instruction in instructions:
            if not any(operator in  instruction for operator in operators):
                new_option = str(option) + str(instruction)
                print("+ detected")
                print("new option: " + str(new_option))
            elif "*" in instruction:
                new_option = int(option) * int(instruction.strip("*"))
                print("* detected")
                print("new option: " + str(new_option))
            elif "/" in instruction:
                new_option = int(int(option) / int(instruction.strip("/")))
                print("/ detected divide by: " + instruction.strip("/"))
                print("old option: " + str(option) + " new option: " + str(new_option))
            elif "->" in instruction:
                new_option = ""
                for c, char in enumerate(instruction):
                    if char == "-":
                        find = instruction[0:(c)]
                        replace_with = instruction[(c+2):]
                for char in str(option):
                    if char == find:
                        new_option += replace_with
                    else:
                        new_option += char
                print("-> detected")
                print("turning: " + find + " into: " + replace_with)
            elif instruction == "oct":
                new_option = str(oct(int(option)))[2:]
                print("oct detected")
            elif instruction == "bksp":
                new_option = str(option)[:-1]
                print("backspace detected")
                if new_option == "":
                    new_option = 0
                print("old option: " + str(option) + " new option:" + str(new_option))
            else:
                print("Unknown Instruction")
            new_options.add(int(new_option))
            results.add(int(new_option))
            print("new options: " + str(new_options))
    print("results for: ",i,":",results)
    print("length of results: " + str(len(results)))
    current_options = new_options.copy()
results_array = list(results.copy())
results_array = sorted(results_array)
print(results_array)
result = 0
for num in results:
    result += num
print("result= " + str(result))