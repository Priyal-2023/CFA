
#To handle Unicode data,use=> encoding='utf-8'
with open(r"Unicode.txt", "r",encoding='utf-8') as file:
    contents=file.read()
    print(contents)

print("Unicode reading done")