import re

randStr = "\\Str"

print(re.search("\\Str", randStr))
print(re.search("\\\\Str", randStr))
print(re.search(r"\\Str",randStr))


phNum = "308-529-087"
if re.search("\w{3}-\w{3}-\w{3}", phNum):
    print("Its a valid phone number")