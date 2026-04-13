#Example for with clause
data=["Pune is best\n",
      "Python version is 3.12\n",
      "Nifty is good for investment\n"
     ]
with open(r"Sunday.txt", "w") as file:
    #File handling start
    file.writelines(data)
    #File handling end
    #No need to close the file explicitly
print("Data Stored Successfully")

