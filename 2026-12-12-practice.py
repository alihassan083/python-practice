# Python practice - 12 December 2026
# From Google Colab Untitled2.ipynb (cells 26, 28-30)

def square(n):
  return n*n

square(4)
print(square(4))

def add(a,b):
  return a+b

print(add(4,5))

while True:
  try:
        cost=int(input("enter cost here: "))
        print(f"Your order has {cost} price")
        break
  except:
        print("enter correct price")

file=open("file.txt","r")
ok=file.read()
print(ok)
