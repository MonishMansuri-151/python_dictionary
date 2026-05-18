# If the value does not start with 4 or 9, select the symbol of the maximal value that can be
#  subtracted from the input, append that symbol to the result, subtract its value, and convert
# the remainder to a Roman numeral.
n = 1994

values = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
symbols = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV"]

final = ""

for i in range(len(values)):
    while n >= values[i]:
        final = final + symbols[i]
        n = n - values[i]

print(final)
