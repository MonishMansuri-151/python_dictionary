lists = [1, 2, 3, 4, 3, 5, 6]
dic = {}
size = len(lists)
start = 0
current = 1
target = 6
while start < size - 1:
    if lists[start] + lists[current] == target:
        dic[lists[start]] = lists[current]

    current += 1
    if current == size:
        start += 1
        current = start + 1
print(dic)
