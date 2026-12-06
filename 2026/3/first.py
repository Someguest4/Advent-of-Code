from unittest import result

file = open("../inputs/3.txt")
grid = []
def printGrid(grid):
    for line in grid:
        print(line)

def checkLine(minIndex,line):
    HashtagIndexes = []
    for i in range(minIndex,len(line)):
        char = line[i]
        if char == "#":
            HashtagIndexes.append(i)
    return HashtagIndexes
def checkCord(y,x):
    try:
        if grid[y][x] == "#":
            return True
        else:
            return False
    except:
        return False


for line in file:
    line = line.strip("\n")
    line_array = []
    for char in line:
        line_array.append(char)
    grid.append(line_array)

printGrid(grid)
result = 0
for r,row in enumerate(grid):
    for c,char in enumerate(row):
        if char == "#":
            HashtagsInRow = checkLine(c+1, row)
            if HashtagsInRow:
                for HashtagInRow in HashtagsInRow:
                    HashtagDistance = HashtagInRow - c
                    if checkCord(r + HashtagDistance,c):
                        if checkCord(r + HashtagDistance, HashtagInRow):
                            result += 1
                            print(result)
