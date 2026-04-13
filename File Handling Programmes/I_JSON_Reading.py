#Load the json data
import json
print('#####starting######')
with open(r"Myplayers.json","r") as file:
    players=json.load(file)
    for data in players:
        print(data)
print('#####ending######')
