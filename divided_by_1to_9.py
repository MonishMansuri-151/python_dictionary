# run a loop 1 to 67 and count how many number divided by 1 to 9
dict = {}
for i in range(1, 68):
    j = 1
    n = i
    res = 0
    # lis = []
    while j <= 9:
        if n % j == 0:
            res = res + 1
        j = j + 1
    dict[i] = res

print(dict)
