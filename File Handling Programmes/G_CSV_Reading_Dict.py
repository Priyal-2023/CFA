import csv
# Reading CSV into a dictionary
print('##### Starting #####')
with open(r"52WeekHigh.csv", "r") as csvfile:
    csvreader = csv.DictReader(csvfile)
    #Lets print all the column names
    print("Headers:",csvreader.fieldnames)
    #print the data using column based approach
    for row in csvreader:
        print(row)
        print(row['Symbol '],row['LTP '])#get only LTP column data
print('##### The End #####')
