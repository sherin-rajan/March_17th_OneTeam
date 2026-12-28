#qns 1
even_numbers=[x for x in range(1,21) if x%2==0]
print(even_numbers)

#qns 2 : sorting
s = {
    "Arun": 78,
    "Meera": 92,
    "Rahul": 65,
    "Anu": 88,
    "Vishnu": 45,
    "Sneha": 95
}

for k in s:
  print(k,":",s[k])

names=[]
for k in s:
  names.append(k)

l=len(names)

for i in range(l):
  for j in range(l-i-1):
    if s[names[j]]<s[names[j+1]]:
      names[j],names[j+1]=names[j+1],names[j]
print(names)

rank=1

for name in names:
  print(f"Rank {rank} : {name} : {s[name]}")
  rank+=1

count=0
print("\nTop 3 students")
for name in names:
  if count<3:
    print(f"1. {name} : {s[name]}")
    count+=1

sorted_dict={}
for name in names:
  sorted_dict[name]=s[name]

print(sorted_dict)

#qns 3 - OOP
class Student:
    total_students = 0

    def __init__(self, name, roll_number, marks):
        self.name = name
        self.roll_number = roll_number
        self.__marks = 0

        self.set_marks(marks)

        Student.total_students += 1
    
    def get_marks(self):
        return self.__marks
    
    def set_marks(self, marks):
        if marks >= 0:
            self.__marks = marks
        else:
            print("Marks cannot be negative")

    @classmethod
    def get_total_students(cls):
        return cls.total_students

    @staticmethod
    def is_valid_marks(marks):
        return 0 <= marks <= 100

    def display_details(self):
        print("Name:", self.name)
        print("Roll Number:", self.roll_number)
        print("Marks:", self.get_marks())


class CollegeStudent(Student):

    def __init__(self, name, roll_number, marks, course):
        super().__init__(name, roll_number, marks)
        self.course = course

   
    def display_details(self):
        super().display_details()
        print("Course:", self.course)


student1 = Student("Arun", 101, 85)
student2 = CollegeStudent("Meera", 102, 92, "Python Full Stack")

print("Student 1 Details:")
student1.display_details()

print("\nStudent 2 Details:")
student2.display_details()

print("\nTotal Students Created:",
      Student.get_total_students())

print("\nChecking Marks:")

marks1 = 85
marks2 = 105

if Student.is_valid_marks(marks1):
    print(marks1, "is valid")
else:
    print(marks1, "is invalid")

if Student.is_valid_marks(marks2):
    print(marks2, "is valid")
else:
    print(marks2, "is invalid")

print("\nUpdating Marks:")
student1.set_marks(90)
print("Updated Marks of Arun:", student1.get_marks())


#qns 4
"""
        1
      2 1 2
    3 2 1 2 3
  4 3 2 1 2 3 4
5 4 3 2 1 2 3 4 5
"""

n=5
for i in range(1,n+1):
  for sp in range(n-i):
    print(" ",end=" ")
  for l in range(i,0,-1):
    print(l,end=" ")
  for r in range(2,i+1):
    print(r,end=" ")
  print()

s = {
    "Arun": 78,
    "Meera": 92,
    "Rahul": 65,
    "Anu": 88,
    "Vishnu": 45,
    "Sneha": 95
}
n=[]
for i in s:
   n.append(i)

l=len(n)
for i in range(l):
   for j in range(l-i-1):
      if s[n[j]]>s[n[j+1]]:
         n[j],n[j+1]=n[j+1],n[j]
for i in n:
   print(i,":",s[i])
        






        
    




    

