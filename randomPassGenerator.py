import random
import string

pass_len = 12
charValues = string.ascii_letters + string.digits + string.punctuation

# #list comprehension [function for i in range(n)]
# res = "".join([random.choice(charValues) for i in range(pass_len)])
# print(res) #more syntax

password = ""
for i in range(pass_len):
    password += random.choice(charValues)
    
print("Your random Password is :", password)