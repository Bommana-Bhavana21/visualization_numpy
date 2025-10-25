"---regex---"
# --> regular expression is one of the advanced data type

# email--> @gmail.com
# match, search, findall methods in regex

# i/p should match with our ownformat(using regex)
regex = r"hello"
ip="world hello"

import re

x=re.search(regex, ip)  # <re.Match object; span=(6, 11), match='hello'>
x=re.match(regex,ip)    # None
x=re.findall(regex,ip)  # ['hello']
print(x)

