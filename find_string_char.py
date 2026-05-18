# string in find occurence of each charcter
str = "banana"
dict = {}
for i in str:
    if i in dict:
        dict[i] += 1
    else:
        dict[i] = 1

print(dict)
