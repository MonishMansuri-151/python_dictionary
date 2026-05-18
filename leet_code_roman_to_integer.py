# leet code problem roman to intger value
s = "xiv"
n = len(s)
dic = {"m": 1000, "d": 500, "c": 100, "l": 50, "x": 10, "v": 5, "i": 1}
# dic = ["m", "d", "c", "l", "x", "v", "i"]
final = 0
for i in range(0, n):
    if i < n - 1 and dic[s[i]] < dic[s[i + 1]]:
        final -= dic[s[i]]
    else:
        final = final + dic[s[i]]
print(final)
