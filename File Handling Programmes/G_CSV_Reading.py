import csv # given by Python
print("starting")
with open(r"52WeekHigh.csv", "r") as file:
    #start=>file handling
    table = csv.reader(file)
    for row in table:
        print("Record:",row)#TO GET ROW
        print("LTP Column:",row[2])#Indexing,To get LTP column
        print("Name & LTP:",row[0:3:2])#Slicing,To get Stock,LTP
     #end=>ending file handling
print("ending")
