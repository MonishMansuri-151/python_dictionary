str = "ababa"
i = 0
dict = {}
while i < len(str):
    j = i
    sub = ""
    while j < len(str):
        sub = sub + str[j]
        # print(sub)
        if sub in dict:
            dict[sub] = dict[sub] + 1
        else:
            dict[sub] = 1

        j = j + 1
    i = i + 1
print(dict)
