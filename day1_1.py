list_elt = []

count = {}
count_keys = []
max1 = 0
max2 = 0
max3 = 0

with open("gitignore/day1_1.txt", "r") as f:
    for line in f:
        list_elt.append(int(line))

for elt in list_elt:
    if elt in count :
        count[elt] = count[elt]+1
    else: 
        count[elt] = 1

keys = list(count.keys())

max1, max2, max3 = keys[0], keys[1], keys[2]

# Order initial top 3 descending by value
if count[max2] > count[max1]:
    max1, max2 = max2, max1
if count[max3] > count[max1]:
    max1, max3 = max3, max1
if count[max3] > count[max2]:
    max2, max3 = max3, max2

for key in keys[3:]:
    elt = count[key]
    if key in (max1, max2, max3):
        continue

    if elt > count[max1]:
        max3 = max2
        max2 = max1
        max1 = key
    elif elt > count[max2]:
        max3 = max2
        max2 = key
    elif elt > count[max3]:
        max3 = key

res = max1*max2*max3

print(max1, max2, max3)

print(res)
