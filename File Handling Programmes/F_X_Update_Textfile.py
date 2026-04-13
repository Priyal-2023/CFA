#Append:To update the existing file
data="SIMS is the best"
#Lets add the data at the end of given file
with open(r"Sunday.txt","a") as file:
    #start=> file operation
    file.write(data) # writelines() can be used
    #end=> file operation
#no need to close the file
print('File updated')