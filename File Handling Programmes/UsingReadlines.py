#1.Open the file
file=open(r"template.txt","r")
#2.Create an empty list to store all the lines
list_of_lines=[]
#3.Get the list of lines from file
list_of_lines=file.readlines()
#4.print the list of lines
print(list_of_lines[::-1])#Indexing or slicing can be applied
#5.close the file
file.close()
