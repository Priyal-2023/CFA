#Introducing With clause to handle the file operations
#No need to close the file.
#using write() to insert a string into a file
with open(r"Friday.txt", "w") as file:
    data="On Friday, Market is not working positively"
    file.write(data)
    #no need to close the file explicitly
print("Data stored successfully")