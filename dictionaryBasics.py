# Dict can have diffrent datatype keys
# Dict can have diffrent datatype values
dict1 ={'Ram':15,'Shyam':28,'Ravan':"Amar",15:"Ramesh"}
print(dict1)
print(dict1.values())
ravan=dict1.get('Ravan')
print(ravan)
dict1.pop('Shyam')
print(dict1)
print(dict1.keys())