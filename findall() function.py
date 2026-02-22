import re

txt="the beautiful ocean"
x=re.findall("ea",txt)

print(x)

txt1="the beautiful ocean"
x1=re.findall("flower",txt1)

if x1:
    print("this is match..")
else:
    print("not match")