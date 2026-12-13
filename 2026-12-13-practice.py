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
