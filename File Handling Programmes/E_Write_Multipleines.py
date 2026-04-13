#writelines() used to write the data in the file.
data=["Pune is best\n","Python version is 3.12\n",
    "Nifty is good for investment\n"]
file=open(r"Sunday.txt", "w")
file.writelines(data)
file.close()
print("Data Stored Successfully,verify Sunday.txt")

