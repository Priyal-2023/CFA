# a mode is used for appending data
data="PSU stocks are very risky at present"
with open(r"Sunday.txt", "a") as file:
    file.write(data) # writelines() can be used here
print("File updated Successfully")
