import re

file = open("sample.txt", "r")
data = file.read()
file.close()

emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", data)

output = open("emails.txt", "w")

for email in emails:
    output.write(email + "\n")

output.close()

print("Email addresses extracted successfully.")
