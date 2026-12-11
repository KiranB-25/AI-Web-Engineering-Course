"""Bonus Question , Clean an email address
"""

#store email in clean
email = " Hamza.Ali@Gmail.com "
clean = email.strip().lower()

#print clean
print(clean)

#check if '@' in clean
print("@" in clean)
print(clean.endswith(".com"))

# store @ in 'at'
at = clean.find("@")

#print 'at'
print(at)

#slice clean from start upto 'at'
sliced_word = clean[ :at]
print(sliced_word)

#print user name with 'f' string
print(f"Username : {sliced_word}")

