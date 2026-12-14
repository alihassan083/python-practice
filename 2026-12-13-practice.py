# Python practice - 13 December 2026
# From Google Colab Untitled2.ipynb (cells 31-35)

file=open("friends.txt","a")
file.write("haji\n")
file.close()


file=open("friends.txt","r")
text=file.read()
print(text)

file=open("friends.txt","r")
text=file.read()
file.close()
name=text.splitlines()
for names in name:
  print(name[0])

file=open("boys.txt","w")
file.write("zabi\n")
file.write("ali\n")
file.write("haji\n")
file.write("yasir\n")
file.close()

file=open("boys.txt","a")
file.write("abbas\n")
file.close()

file=open("boys.txt","r")
text=file.read()
file.close()
name=text.splitlines()
name.remove("haji")
print(name)

file=open("boys.txt","w")
for names in name:
  file.write(names + "\n")
file.close()

#file=open("fruits.txt","w")
#file.write("apple\n")
#file.write("mango\n")
#file.write("banana\n")
#file.close()

file=open("fruits.txt","r")
text=file.read()
file.close()
name=text.splitlines()
name.remove("banana")
print(name)

file=open("fruits.txt","w")
for names in name:
  file.write(names + "\n")
file.close()

cars=open("cars.txt","w")
cars.write("toyota\n")
cars.write("honda\n")
cars.write("suzuki\n")
cars.close()

cars=open("cars.txt","r")
text=cars.read()
cars.close()
name=text.splitlines()
name.remove("honda")
print(name)

cars=open("cars.txt","w")
for names in name:
  cars.write(names + "\n")
cars.close()

# Later 13 December 2026 practice from Untitled2.ipynb (cells 33-36)
# Checked on 14 December 2026; cells 35-36 were run on 13 December evening.

file=open("boys.txt","w")
file.write("b1\n")
file.write("b2\n")
file.write("b3\n")
file.write("b4\n")
file.close()

file=open("boys.txt","a")
file.write("b5\n")
file.close

file=open("boys.txt","r")
text=file.read().splitlines()
text.remove("b1")
print(text)
file.close()

file=open("boys.txt","w")
for name in text:
  file.write(f"{name}\n")
file.close()

if name in text:
  text.remove(name)
else:
  print("name majood nhi" )

# 1. Likhna: file mein 3 fruits likho
copy=open("fruits.txt","w")
copy.write("apple\n")
copy.write("mango\n")
copy.write("grapes\n")
copy.close()

# 2. Parhna: file se list banao
copy=open("fruits.txt","r")
fruit=copy.read().splitlines()
copy.close()

# 3. User se fruit ka naam lo
remove_fruit=input("Enter fruit to remove: ")

# 4. Check karo: kya fruit list mein hai?
if remove_fruit in fruit:
  fruit.remove(remove_fruit)        # list se hatao
  copy=open("fruits.txt","w")       # file dobara likhne ke liye kholo
  for fru in fruit:
    copy.write(f"{fru}\n")        # har fruit likho (loop ke andar sirf write)
  copy.close()                      # FIX: loop ke BAHAR, ek hi bar band karo
  print("Fruit is removed")         # FIX: loop ke BAHAR, ek hi bar message
else:
  print("This fruit is not in the list")

file=open("car.txt","w")
file.write("tesla\n")
file.write("mercedi\n")
file.close()

file=open("car.txt","r")
car=file.read().splitlines()
file.close()

remove_car=input("enter car name to remove:")

if remove_car in car:
  car.remove(remove_car)
  file=open("car.txt","w")
  for ca in car:
    file.write(f"{ca}\n")
    file.close()
  print("car is removed")
else:
  print("this item is not available")

file=open("student.txt","w")
file.write("ali\n")
file.write("hassan\n")
file.write("shabbir\n")
file.write("shahzaib\n")
file.close()

file=open("student.txt","r")
student=file.read().splitlines()
file.close()

old=input("enter name of student to remove")
new=input("enter name of student to add")

if old in student:
  index=student.index(old)
  student[index]=new
  file=open("student.txt","w")
  for stu in student:
    file.write(f"{stu}\n")
  file.close()
  print("student is removed")
else:
  print("student not found")
