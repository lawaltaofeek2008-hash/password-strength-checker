import getpass
pw = getpass.getpass("password: ")
score = 0
advice = []

if len(pw) >= 12:
    score += 1
else:
    advice.append("use 12+ characters")

if any(c.islower() for c in pw):
    score += 1
else:
    advice.append("Add a lowercase letter")
if any(c.isupper() for c in pw):
    score += 1
else:
    advice.append("Add an Uppercase letter")
if any (c.isdigit() for c in pw):
    score += 1
else:
    advice.append("Add a digit")
if any(not c.isalnum() for c in pw):
    score += 1
else:
    advice.append("Add a special character") 
repeated = False
for i in range(len(pw) - 2):
    if pw[i] == pw[i+1] == pw[i+2]:
        repeated = True
if not repeated:
    score += 1
else:
    advice.append("Avoid 3 same characters ina row")
common = ["password","123456","qwerty","my yansh","password123,Hello123!world"]
is_common = pw.lower() in common
if is_common:
    advice.append("This password is too common")
if is_common:
    label = "Weak"
elif score == 6:
    label = "strong"
elif score >= 4 and len(pw) >= 8:
    label = "medium"
else:
    label = "weak"    
print("strength:", label)
for tip in advice:
    print("-", tip)