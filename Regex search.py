import re

txt="the beautiful ocean"
x=re.search("^the.*ocean$",txt)

if x:
    print("match txt..")
else:
    print("Not match")