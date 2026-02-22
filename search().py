import re

txt="the beautiful ocean"
x=re.search("\s",txt)

print("white space character is located in possition:",x.start())
