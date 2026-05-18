# find  string  occurence of  count vowel  charcter
str = "education"
dict = {"vowel": " "}
for i in str:
    if i == "a" or i == "e" or i == "i" or i == "o" or i == "u":
        dict["vowel"] += i
print(dict)
