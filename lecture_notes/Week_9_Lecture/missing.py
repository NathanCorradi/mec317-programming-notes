filename = "not_here.txt"
try:
    with open(filename, encoding = 'utf-8') as f:
        context = f.read()
except FileNotFoundError:
    print(f"Error, the file {filename} does not exist.")