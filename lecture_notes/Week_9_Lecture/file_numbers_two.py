filename = 'pi_number.txt'
with open(filename) as file_object:
    lines = file_object.readlines()

for line in lines:
    print(line.strip())

pi_string = ''
for line in lines:
    pi_string += line.strip()

print(pi_string)
print(len(pi_string))

