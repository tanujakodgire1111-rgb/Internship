# string methods

Name = input("Enter the student name: ")
print("Name in uppercase: ", Name.upper())
print("Name in lowercase: ", Name.lower())
print("Lenght of Name is: ", len(Name))
print("first letter is: ",Name[0])
print("last letter is: ",Name[-1])

# checking  

add = input("enter email address: ")
print("add is: ", add)
if '@' in add:
    print("email entered successfully!")
else:
    print("email is not valid!")
print("check: ", add.endswith(".com"))

# String Concatenation

fname = input("enter the first name : ")
print("fname is : ", fname)
lname = input("enter the last name: ")
print("lname is: ",lname)
name =  " ".join([fname,lname])
print(" full name", name)
print("after strip: ", name.strip())

