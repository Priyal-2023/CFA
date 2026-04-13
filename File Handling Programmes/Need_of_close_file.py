#To write the single line inside the file.
#use write() to store the data inside file

file=open(r"Sunday.txt", "w")
data="Next Monday market will be up"
file.write(data)
print("Data stored successfully")
#file.close()
flag=True
while flag:
    d=input('To run again press 1 or 0 to stop it')
    if d==1:
        flag=True
    else:
        flag=False
