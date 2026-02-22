import re

txt="This is my Book"     #\A staring this
x=re.findall("\AThis", txt)
print(x)
if x:
  print("Yes match!")
else:
  print("No match")

txt="This is my Book"     #\b check ook is present in txt
x=re.findall(r"ook\b", txt)
print(x)
if x:
  print("Yes match!")
else:
  print("No match")

txt="This is my Book"     #\B check ook is present in txt
x1=re.findall(r"\Bis", txt)
print(x1)
if x:
  print("Yes match!")
else:
  print("No match")

txt="This is my Book"     #\d contain  any digit #\D no digit character
x=re.findall("\d", txt)
print(x)
if x:
  print("Yes match!")
else:
  print("No match")

txt="This is my Book"     #\s count every white space  #\S no white space print
x=re.findall("\s", txt)
print(x)
if x:
  print("Yes match!")
else:
  print("No match")

txt ="the1 Beautiful ocean!!"   #\w match any word,character,digit  #\W not contain any word

x =re.findall("\W",txt)
print(x)
if x:
    print("match")
else:
    print("not match")

txt ="the Beautiful ocean"  #\W check string end with "ocean"
x =re.findall("ocean\Z",txt)
print(x)
if x:
    print("match")
else:
    print("not match")



