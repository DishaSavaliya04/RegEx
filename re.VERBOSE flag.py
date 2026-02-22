import re
txt="The rain in Spain falls mainly on the plain"

pattern = """
[A-Za-z]* #starts with any letter
ain+      #contains 'ain'
[a-z]*    #followed by any small letter
"""
print(re.findall(pattern,txt,re.VERBOSE))

