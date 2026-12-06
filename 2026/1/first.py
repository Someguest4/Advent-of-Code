from unittest import result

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
most_often=[(0,0)] * 3
for id in counts:
    count = counts[id]
    #print((id, count))
    if count > most_often[2][1]:
        most_often.pop()
        if count >= most_often[0][1]:
            most_often.insert(0,(id,count))
        elif count >= most_often[1][1]:
            most_often.insert(1,(id,count))
        else:
            most_often.append((id,count))
#print(most_often)
result = 1
for item in most_often:
    result = result * item[0]

#print(result)



