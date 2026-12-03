filename = 'one-million.txt'
with open(filename) as file_object:
    lines = file_object.readlines()

pi_string = ''
for line in lines:
    pi_string += line.strip()

print(f"{pi_string[:50]} etc. etc.")
print(len(pi_string))

sekvens = input("Enter a number sequence you are looking for: ")
if sekvens in pi_string:
    print("Your sequence appears in the first million digits of pi!")
else:
    print("Your sequence does NOT appear in the first million digits of pi.")