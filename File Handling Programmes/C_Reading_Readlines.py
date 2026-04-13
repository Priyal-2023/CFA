#By using Readlines(),we can read the file line by line
#Also reading the data by using Indexing and Slicing.
line="="*25
print(line+"Starting"+line)
file=open(r"template.txt", "r")
##Returning the all lines in the LIST
list_of_lines=file.readlines()
for line in list_of_lines[::-1]:
    print(line[0])
print("Total Lines are ",len(list_of_lines))
#after successful operation on the given file, close the file by using close()
file.close()
print(line+"Ending"+line)