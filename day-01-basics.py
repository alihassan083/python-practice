# Day 01: Python basics practice by Ali Hassan
# Written by Ali himself on 30 Nov 2026

city = "kotsamaba"
print(f"My City name is {city}")

birth_year = 2009
age = 2026 - birth_year
if age >= 18:
    print(f"YOU are {age} years old and you are adult")
else:
    print("You are minor")

name = input("Enter Your Name here")
print(f"Hello {name}")

number = int(input("Enter Your number"))
for i in range(2):
    print(f"{number}*{i}={number*i}")

number1 = int(input("enter number1"))
if number1 % 2 == 0:
    print("even")
else:
    print("odd")

marks = int(input("enter your marks"))
if marks >= 80:
    print("grade a")
elif marks >= 60:
    print("grade b ")
elif marks > 40:
    print("grade c")
else:
    print("fail")

for i in range(1, 11):
    print(i)

for i in range(4):
    print("python2")

for i in range(1, 6):
    print(f"{i}*{i}={i*i}")
