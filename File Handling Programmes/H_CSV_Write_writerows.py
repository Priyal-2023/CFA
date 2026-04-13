import csv
dataset=[
    ["Id","Name","DOB","EMAIL"],
    [10,'Sachin Tendulkar','24-Apr-73','tendulkar@gmail.com'],
    [7,'MS Dhoni','07-July-83','msdhoni@outlook.com']
    ]
with open(r'MyStudents.csv', 'w', newline="") as file:
    writer=csv.writer(file)
    writer.writerows(dataset)

print("MyStudents.csv updated successfully, pls verify")
