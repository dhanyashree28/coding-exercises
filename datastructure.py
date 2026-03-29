#Data STRUCTURE
#ACCESS VALUEE 

student = {"name":"shalinee","age":26}
print(student["name"])
print(student.get("age"))


#UPDATE AND ADD

student["age"] = 27
student["city"]="delhi"

for key,value in student.items():
    print(key,":",value)


#LOOP THROUGH

age = {"adult":25,"minnor":15,"middleage":50}
age["younger"]=70
age["minnor"]=17
for key,value in age.items():
     print(key,":",value)

salary = {"jhon":50000,"charle":688990,}
print(salary["jhon"])
salary["gyfgfgh"]=768767
for key,value in salary.items():
    print(key,":",value)


#TUPLES WITH COUNT AND INDEX

number = (1,2,3,4,5)
print(number)

number = (1,2,3,4,5)
print(number.count(2))

number = (1,2,3,4,5)
print(number[0])


#UNION , INTERSECTION , DIFFERENCE

a = {1,2,3,4}
b = {4,5,6,7}
print(a&b)
print(a|b)
print(a-b)

s = {"student":"monisha","marks":90,"students":"disha","markss":85}
for key,value in s.items():
    print(key,":",value)

s = {"students":["monisha","disha","shalinee","priya"],"marks":[90,45,80,67]}
for key,value in s.items():
   print(key,":",value)

number = (1,2,3,4,5)
print(len(number)

#PRINT ONLY THE KEYS

s = {"student":"monisha","marks":90,"students":"disha","markss":85,}
print(s.keys())


#PRINT ONLY THE VALUES

s = {"student":"monisha","marks":90,"students":"disha","markss":85}
print(s.values())

#PRINT BOTH KEYS AND VALUES

s = {"student":"monisha","marks":90,"students":"disha","markss":85}
print(s.keys(),":",s.values())

#USING MEMBERSHIP OPERATORS

f = {"fruits":["apple","banana","mango"],"counts":[2,4,5]}
print("apple" in f["fruits"])

f = {"fruits":["apple","banana","mango"],"counts":[2,4,5]}
print("apple" not in f["fruits"])

#SIMPLE CODE USING FUNCTION

def fruit():
    print("apple")
fruit()

#FINDING EVEN OR ODD USING FUNCTION

def num():
 n = int(input("enter the number:"))
 if n%2 == 0:
     print("it is a even")
 else:
     print("it is odd")
num()

#MULTIPLE CONDTIONS

def age():
 age = int(input("enter a age: "))
 if age < 18:
    print("This age comes under child")
 elif age > 18 and age < 25:
    print("This age comes under adult")
 elif age > 25 and age < 50:
    print("This age comes under middle adulthood")
 elif age > 50 and age < 75:
    print("The age comes under early age old")
 else:
    print("The age comes under oldage")
age()

#ADD TWO NUMBERS

def sum():
    a = int(input("enter the number:"))
    b = int(input("enter the number:"))
    s = a + b
    print("sum=",s)
sum()

#ANOTHER METHOD OF ADDING TWO NUMBERS

def sum(a=10,b=20):
    s = a + b
    print("sum=",s)
sum()

#HERE HELLO IS CONSTANT AND WE CHANGE CHANGE NAME

def student():
    name = input("enter the name:")
    print("hello",name)
student()

#PALINDROME

def palindrome():
    s = input("enter the name:")
    if s == s[::-1]:
     print("it is a palindrome")
    else:
     print("it is not palindrome")
palindrome()
     
    
#REVERSE OF STRING

def reverse():
  name = input("enter the name:")
  reversed_str = name[::-1]
  print("reversed",reversed_str)
reverse()


#LARGEST OF TWO NUMBERS

def lar():
    n1 = int(input("Enter the first number: "))
    n2 = int(input("Enter the second number: "))
    if n1 < n2:
        print("N2 is greather")
    else:
        print("N1 is greather")
lar()

#SQUARE OF NUMBERS

def sq():
 n1 = int(input("Enter the number:"))
 square = n1**2
 print("square of a number is:",square)
sq()

#SIMPLE CALCULATOR FOR ADDTION,SUBRACTION,MULTIPLICATION,DIVISION

def calculator():
 n1 = int(input("Enter the first number: "))
 n2 = int(input("Enter the second number: "))
 op = input("Enter the operator: ")
 if op == '+':
     print(n1+n2)
 elif op == '-':
     print(n1-n2)
 elif op == '/':
     print(n1/n2)
 elif op == '*':
     print(n1*n2)
 elif op == '//':
     print(n1//n2)
 else:
    print("This is not a operator")
calculator()
 
 
#IF NUMBER IS DIVISIBLE BY 5 AND 3

num = int(input("Enter the number : "))
if num%5 == 0 and num%3  == 0:
    print("it is divisible by 5 and 3")
elif num%5 == 0:
    print("It is divisible by 5")
elif num%3 == 0:
    print("It is divisible by 3")
else:
    print("it is not divisible by 5 and 3")
 
 
#PASSWORD LENGTH IS GREATHER LENGTH IS 8

password = input("Enter the password :")
if len(password) > 8:
    print("password is greather than 8")
else:
    print("password is lesser than 8") 
 
#1.TUPLE OPERATIONS

tuple = (1,2,3,4,5)
print(tuple[2])

#CONCATENATION OF TWO TUPLES

t1 = (1,2,3,4,5)
t2 = (6,7,8,9,0)
con = t1 + t2
print(con)

#SET OPERATIONS

s1 = {"apple","orange","watermelon"}
s2 = {"banana","orange","pineapple"}
print(s1 | s2)
print(s1 & s2)
print(s1 - s2)

s = {1,2,3,4,5,6}
s.discard(6)
print(s)

    
 
