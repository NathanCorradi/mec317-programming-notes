import json 
nummers = [2,3,45,7,11,13]
filename = 'nummers.json'
with open(filename, 'w') as f:
    json.dump(nummers, f)