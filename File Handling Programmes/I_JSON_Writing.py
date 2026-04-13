
import json
data = [
    {'Name': 'Sachin Tedulkar', 'Age': 40, 'Occupation': 'Cricket'},
    {'Name': 'Raj Kapoor', 'Age': 65, 'Occupation': 'Actor'}
    ]
with open(r"Myplayers.json", "w") as file:
    json.dump(data, file)

print('Data loaded into Myplayers.json file')