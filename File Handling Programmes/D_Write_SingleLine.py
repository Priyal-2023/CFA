#To write the single line inside the file.
#use write() to store the data inside file
file=open(r"Pune.txt", "w")
data="Pune is very beautiful city."
file.write(data)
print("Data stored successfully")
file.close()
