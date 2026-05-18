# print table

# dict = {i: {j: i * j for j in range(1, 11)} for i in range(2, 7)}
# print(dict)

# 2 lists ko zip karke dictionary banao:

keys = [1, 2, 3]
values = ["A", "B", "C"]
dict = {keys,values:for (keys, values) in zip((keys, values))}
print(dict)
