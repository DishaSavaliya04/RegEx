import re
txt="the beautiful ocean"
x=re.sub("\s","D",txt)
print(x)

txt="the beautiful ocean"
x1=re.sub("\s","D",txt,1)
print(x1)