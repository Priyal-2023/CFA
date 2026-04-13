#Reading from text file using 'r' mode
file=open(r"Details.txt", "r")
#get the data or contents from file.
data=file.read()
#display the data or contents taken from file
print(data)
#after successful operation on the given file, close the file by using close()
file.close()
