import base64
import random

specialChars = ["!", "$", "%", "^", "&", "*"]

forname = input("What is your firstname? ")
surname = input("What is your surname? ")
dob = input("What is your DOB in dd/mm/yy? ")

def rngCheck():
    specialChar = specialChars[random.randint(0, len(specialChars) - 1)]

    return str(specialChar)

passwd = str(random.randint(0,1000)) + rngCheck() + forname[0:2] + rngCheck() + str(random.randint(0,1000)) + rngCheck() + surname[2:4] + rngCheck() + str(random.randint(0,1000)) + rngCheck() + dob[6:8] + rngCheck() + str(random.randint(0,1000))
print(passwd)
passwdBytes = passwd.encode("ascii")
passwd = base64.b64encode(passwdBytes)

print(str(passwd)[2:len(passwd)])