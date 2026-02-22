import re

txt="""this 
is 
my
home."""
print(re.findall("is.home",txt,re.DOTALL))
