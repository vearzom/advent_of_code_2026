list_elt = []

count = {}
count_keys = []


with open("gitignore/day1_1.txt", "r") as f:
    for line in f:
        list_elt.append(int(line)) 

for elt in list_elt:
    if elt in count :
        count[elt] = count[elt]+1
    else: 
        count[elt] = 1

keys = list(count.keys())

# Order initial bottom 3 ascending by count
min1, min2, min3 = keys[0], keys[1], keys[2]
if count[min2] < count[min1]:
    min1, min2 = min2, min1
if count[min3] < count[min1]:
    min1, min3 = min3, min1
if count[min3] < count[min2]:
    min2, min3 = min3, min2

for key in keys[3:]:
    elt = count[key]
    if elt < count[min1]:
        min3 = min2
        min2 = min1
        min1 = key
    elif elt < count[min2]:
        min3 = min2
        min2 = key
    elif elt < count[min3]:
        min3 = key

res = min1*min2*min3

print(min1, min2, min3)

print(res)
