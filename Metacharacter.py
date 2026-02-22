import re

txt="the Beautiful ocean"
x=re.findall("[a-m]",txt)
print(x)

# Find all digit 
txt ="Total 50 student present"
x =re.findall("\d",txt)
print(x)

txt = "hello student"
x =re.findall("he..o",txt)
print(x)

txt ="hello planet"
x =re.findall("he.+o",txt)
print(x)

txt = "hello student"
x =re.findall("he.?o",txt)
print(x)

txt ="hello planet"
x =re.findall("p.{4}t",txt)
print(x)

txt ="the Beautiful ocean"
x =re.findall("ocean|the",txt)
if x:
    print("match")
else:
    print("not match")










