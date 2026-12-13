# Python practice - 11 December 2026
# From Google Colab Untitled2.ipynb (cells 15-25)

password=""
while password!="<placeholder>":
   password=(input("enter password: "))
   if password!="<placeholder>":
    print("enter again")
print("accessed")

district={"cities":4 , "population":1500,"commettee":"10" ,"shops":2000}
district["cities"]=7
district["commettee"]=16
district["schools"]=3000
print(f"{district['cities']},{district['population']},{district['commettee']}")

student={"name":"ali","city":"kot","age":"22","education":"bSIT"}
for stu in student:
  print(f"{stu}:{student[stu]}")

prices={"rice":"100","sugar":"200","oil":"300","tea":"400"}
for item in prices:
  print(f"{item}:{prices[item]}")

subjects={"english":35,"math":70,"isl":90,"phy":30}
for mark in subjects:
  if subjects[mark]>40:
     print(f"{mark}:pass")
  else:
       print("fail")

def slam(name):
  print(f"hello {name}")

slam("ali")

def hello(name):
  print(f"hello {name}")

hello("zabi")
hello("haji")

def multiple(a,b):
  return a*b

multiply=multiple(4,6)
print(multiply)

def add(a,b):
  return a+b

add(5,6)
result=add(5,6)
print(result)
print(result*2)

def even(numb):
  if numb % 2 == 0:
    return "number is even"
  else:
    return "odd"

print(even(9))
print(even(6))
print(even(4))

def check_grade(marks):
  if marks>=80:
    return "grade a"
  elif marks>=70:
    return "grade b"
  elif marks>=60:
    return "grade c"
  else:
    return "fail"

print(check_grade(85))
print(check_grade(80))
print(check_grade(40))
print(check_grade(64))
