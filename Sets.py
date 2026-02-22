import re

txt ="the Beautiful ocean"  # check "ean" in txt
x =re.findall("[ean]",txt)
y =re.findall("[^ean]",txt)
print(x)
print(y)
if x:
    print("match")
else:
    print("not match")


txt ="the Beautiful ocean"  # check any character between[a-s]
x =re.findall("[a-s]",txt)
print(x)
if x:
    print("match")
else:
    print("not match")


txt ="In 7:15 reading Time!"  # check any digit
x =re.findall("[0123]",txt)
x1 =re.findall("[0-9]",txt)
x2=re.findall("[0-5][0-9]",txt)
x3=re.findall("[a-zA-Z]",txt)
x4=re.findall("[!]",txt)
print(x)
print(x1)
print(x2)
print(x3)
print(x4)
if x:
    print("match")
else:
    print("not match")


