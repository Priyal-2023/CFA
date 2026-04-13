#Using writerows
import csv
data = [
    {'Name': 'Sachin Tedulkar', 'Age': 40, 'Occupation': 'Cricket'},
    {'Name': 'Raj Kapoor', 'Occupation': 'Actor','Age': 65}
    ]
with open(r'Developers.csv', mode='w', newline='') as csvfile:
    fieldnames = ['Name', 'Age', 'Occupation']
    csvwriter = csv.DictWriter(csvfile, fieldnames=fieldnames)
    csvwriter.writeheader()
    csvwriter.writerows(data)
print('File created successfully')
