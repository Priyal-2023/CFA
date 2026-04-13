import csv
columns=["Id","Name","DOB","EMAIL"]
row1=[10,'Sachin Tendulkar','24-Apr-73','tendulkar@gmail.com']
row2=[7,'MS Dhoni','07-July-83','msdhoni@outlook.com']

with open(r'Players.csv', 'w', newline="") as file:
    writer=csv.writer(file)
    writer.writerow(columns) # Column Names for given Table
    writer.writerow(row1) # first row in the Table
    writer.writerow(row2) # second row in the table

print("Players.csv is created,please verify")
