import re

txt = "The rain in Spain"
x = re.search("ai", txt)
print(x)

txt1="the Beautiful ocean"
x1=re.search(r"\bB\w+",txt1)
print(x1.span())

txt = "It is a beautiful Nature"
x= re.search(r"\b N\w+", txt)
print(x.string)

txt = "the Beautiful ocean"
x = re.search(r"\bB\w+", txt)
print(x.group())




