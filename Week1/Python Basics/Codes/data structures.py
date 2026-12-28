#list
list = []
for i in range(1,6):
    m = int(input("enter marks"))
    list.append(m)
    s = sum(list)
print("sum is: ",s)
print(list[1])
# print(list.sort())
l = [11,10,12]
print(list.extend(l))
print(l.sort())
print(l)
print(l.reverse())
print(l)
l1 = [22,22,112]
print(l.extend(l1))
print(l)

# tuple

t = (10, 20, 30, 10, 40, 10, 50)

print(t.count(10))
print(t.index(30))
print(len(t))
print(max(t))
print(min(t))
print(sum(t))
print(t[1:5])
print(t[::-1])

# set
s = {10, 20, 30, 40, 50}

print(s)
print(len(s))

s.add(60)
print(s)

s.update([70, 80, 90])
print(s)

s.remove(20)
print(s)

s.discard(100)
print(s)

s.pop()
print(s)

print(30 in s)

s.clear()
print(s)

s = set()

for i in range(5):
    n = int(input("Enter number: "))
    s.add(n)

print("Set:", s)
print("Length:", len(s))

n = int(input("Enter number to search: "))

if n in s:
    print("Element found")
else:
    print("Element not found")

a = {10, 20, 30, 40, 50}
b = {30, 40, 50, 60, 70}

print("Union:", a.union(b))
print("Intersection:", a.intersection(b))
print("Difference A-B:", a.difference(b))
print("Difference B-A:", b.difference(a))
print("Symmetric Difference:", a.symmetric_difference(b))

# dictionary
student = {
    "name": "Rahul",
    "roll": 101,
    "branch": "IT",
    "marks": 85
}

print(student)

print("Name:", student["name"])
print("Marks:", student.get("marks"))

student["city"] = "Pune"
print("After adding:", student)

student["marks"] = 95
print("After updating:", student)

student.pop("branch")
print("After removing:", student)

print("Keys:", student.keys())
print("Values:", student.values())
print("Items:", student.items())

print("Length:", len(student))
student = {}

student["name"] = input("Enter name: ")
student["roll"] = int(input("Enter roll number: "))
student["branch"] = input("Enter branch: ")
student["marks"] = int(input("Enter marks: "))

print("Student Details:", student)

for k, v in student.items():
    print(k, ":", v)

