#arthimetic operators
a=10
b=20
print("sum=", a+b)
print("sub=", a-b)
print("multi=", a*b)
print("div=", a/b)
print("moduls=", a%b)
print("power=", a**b)
print("floor div=",a//b)

#check whether a number is even or odd
num=int(input("enter any number:"))
if num%2==0:
    print(num, "is even number")
else:
    print(num,"is odd number")


#check whether a number is divisible by 3 and 5
c=int(input("enter any number:"))
if c%3==0 and c%5==0:
    print(c,"is divisible by 3 and 5")
else:
    print(c,"is not divisible by 3 and 5")



#compare two numbers and print the largest one
no=int(input("enter first number:"))
no1=int(input("enter second number:"))
if no>no1:
    print(no,"is largest number:")
else:
    print(no1,"is largest number:")

#check whether a word contains the letter "a"
word=input("enter any word:")
if "a" in word:
    print(word,"contains the letter a")
else:
    print(word,"does not contain the letter a")
 
#check if a person is eligible to  vote
age=int(input("enter your age:"))
if age >=18:
    print("you are eligible to vote")
else:
    print("you are not eligible to vote")


#check if a number is positive, negative or zero
num=int(input("enter any number:"))
if num>0:
    print(num,"is positive number")
elif num<0:
    print(num,"is negative number")
else:
    print(num,"is zero")


#calculate grades (A,B,C,FAIL)
marks=int(input("enter yours marks:"))
if marks>=90:
    print("your grade is A")
elif marks>=80:
    print("your grade is B")
elif marks>=60:
    print("your grade is C")
else:
    print("you  are  FAIL")


#check if a year is leap year or not
year=int(input("enter any year:"))
if (year%4==0) and (year%100!=0 or year%400==0):
    print(year,"is a leap year")
else:
    print(year,"is not a leap year")


#finfd the largest of three numbers
num1=int(input("enter first number:"))
num2=int(input("enter second number:"))
num3=int(input("enter third number:"))
if num1>num2 and num1>num3:
    print(num1,"is largest number")
elif num2>num3 and num2>num1:
    print(num2,"is largest number")
else:
    print(num3,"is largest number")