import re

txt="""this 
is 
a
Beautiful 
Flower"""
print(re.findall("^ti", txt, re.MULTILINE))

