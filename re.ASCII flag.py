import re

txt="&nature"
print(re.findall("\w",txt,re.ASCII))

txt="&nature"
print(re.findall("\w",txt,re.A))