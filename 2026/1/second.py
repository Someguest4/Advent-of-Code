from cmath import inf

file = open("../inputs/1.txt")
ids=[]
for line in file:
    ids.append(int(line))

counts = {}
for id in ids:
    if id in counts.keys():
        counts[id] += 1
    else:
        counts[id] = 1

#print(counts)
least_often = [(0,inf)] * 3
for id in counts:
    count = counts[id]
    #print((id, count))
    if count < least_often[2][1]:
        least_often.pop()
        if count <= least_often[0][1]:
            least_often.insert(0,(id,count))
        elif count <= least_often[1][1]:
            least_often.insert(1,(id,count))
        else:
            least_often.append((id,count))

#print(least_often)
result = 1
for item in least_often:
    result *= item[0]

#print(result)