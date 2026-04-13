#write() used to write the multiple lines.
data=["Pune is best\n",
      "Python version is 3.12\n",
      "Nifty is good for investment\n"
     ]
file=open(r"Friday.txt","w")
for line in data:
    file.write(line) #or file.write(line+'\n')
print("data inserted in the file")
file.close()