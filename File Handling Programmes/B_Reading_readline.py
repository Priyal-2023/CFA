# using readline() function to read a single line at a time.
file=open(r"template.txt", "r")
#get the data or contents from file.
data=file.readline()
#reading no of characters can be customized.
#display the data or contents taken from file
print(data)
#after successful operation on the given file,
#close the file by using close()
file.close()
