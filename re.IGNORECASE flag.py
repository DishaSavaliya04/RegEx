import re
txt="this is a Beautiful Flower"

print(re.findall("flower", txt, re.IGNORECASE))



txt="this is a Beautiful Flower"
print(re.findall("flower", txt, re.I))