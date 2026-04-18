import re

pattern = 'was'
text = 'i was man'

# match = re.search(pattern, text)
# print(match)

match = re.finditer(pattern, text)
for m in match:
    print(m.span())