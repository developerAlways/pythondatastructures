# Logest Plaindromic Substring
import re
def romanToInteger(romanVal):
    total_Val = 0
    romanVals = {
        "I" : 1,
        "II" :2,
        "III" :3,
        "IV" :4,
        "V" :5,
        "VI" :6,
        "VII" :7,
        "VIII" :8,
        "IX" :9,
        "X" :10,
        "L":50
    }
    romanNumber = re.split("", romanVal)
    for i in romanNumber:
        if i in romanVals:
            total_Val += romanVals[i]
    return total_Val


print(romanToInteger("VIII"))