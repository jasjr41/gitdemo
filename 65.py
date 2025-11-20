 # # j=int(input("eneter a number4"))
 # # # if len(j)>10:
 # # #     print("it is greater than 10 ")
 # # # else:
# # # #     print("it is lesser thann 10")
# # # l= ['jaskirat', "singh "]
 # # if "singh " in l:
# # #     print("yes")
 # # else:
 # #     print("no") 
# # a= int(input("enetr the percentage:"))
# # if a>=90:
# #     print( " exelent")
# # elif a>=80:
# #     print("good")
# # elif a>=60:
# #     print("gooddd")
# # elif a>=40:
# #     print("goodddddd")
# # elif a>=30:
# #     print("not good")
# # else:
# #     print("fails")
# i=5
# while(i<100):
#     print(i)
# #     i+=1
# i=0
# while(i<100):
#       print("jaskirat")
#       i+=1
# for  i in range(100):
 
#    if(i==45):
#         continue
#    print(i)
# n= int(input("eneter a number"))
# i=0
# for i in range(11):
#     print (f"{n} x {i}={n*i5
#                          }")
#     i+=1
# l =["henry", "jass", "simran"]

# for name in l:
#    if(name.startswith("s")):
#       print(f"hello,{name}")
# n = int(input("eneter  a number"))
# for i in range(2, n):
#    if (n%i==0):
#       print("not prime")
#    break
# else:
#    print("prime")
# sum= 0
# for i in range(10):
#    sum+=i
   
# print(sum)
# n= int(input( "enter a number "))5

# f=1
# for i in range (1, n + 1):
#    f=f*i
# print(f" factorial of {n} is {f}")
# n= int(input ("enetr a number "))
# for i in range (1, n+1 ):
#     print(" "* (n-i), end="")
#     print("*"*(2*i -1), end="")
#     print("")
# n= int(input("enter a number"))
# for i in range (1, n+1):
#     print("*", end="")
#     print("  "*(n-2), end="")
#     print("*", end="")
#     print("")
# n= int (input("enter a number: "))
# i=10
# for i in range (1, 11):
#     print(f"{n}*{10-i}={n*(11-i)}")
#     i-=1
# def avg():
#     a= int(input("enetr the marks of  the maths:"))
#     b= int(input("enetr the marks of  the sci: "))
#     c= int(input("enetr the marks of  the sst: "))
#     average= (a+b+c)//3
#     print(f" average of the marks is {average}")
# MARKS1= input("enter the name  of student:")
# avg()

# MARKS2= input("enter the name  of sytudent:")
# avg()
# def fac():
#     n= int(input("enter a numbr: "))
#     f=1
#     for i in range (1, n+1):
#         f=f*i
#     print(f"the factorial of {n} is {f}")
# fac()
# def factorial(n):
#     if(n==1 or n==0):
#         return 1
#     return n * factorial(n-1)


# n= int(input("enter a number: "))
# print(f"the factorial of {n} is {factorial(n)}")
# def star():
#     n= int( input("eneter  a number: "))
#     for i in range (1, n-1):
#         print(""* i, end="")
#         print("*"* (i-1), end="")
#         print(""*(i+1), end="")
# star()
# def sum():
    
#     sum=0
#     for i in range (n+1):
#         sum+=i
#     return sum
# n= int(input("enter a number: "))
# sum=sum()
# print(f"the total of is {sum}")
# def con():
#     n= int (input("enter a number: "))
#     return n* 2.54
# print(f"the conversion of inches into cm is {con()}")
# def tabe():
#     n= int(input("enter a number: "))
#     for i in range (11):
#         print(f"{n}*{i}={n*i}")
# tabe()/
# def star(n):
#     if (n==0):
#         return
#     print("*"*n)
#     star(n-1)
# star(5)
# import  random 
# com= random.choice([1,2,3])
# mydic={"s":1, 'w':2, "g":3}
# mystr= input(" enter the name: ")
# mynum= mydic[mystr]
# if (mynum==com):
#     print("draw")
# else:
#     if mynum==2 and com==1:
#         print("you win")
#     elif mynum==3 and com==1:
#         print("you lose")
#     elif mynum==1 and com==2:
#         print("you lose ")
#     elif mynum==3 and com==2:
#         print("you win")
#     elif mynum==2 and com==3:
#         print("you lose")
#     elif mynum==1 and com==3:
#         print("you win")
#     else:
#         print("error ")

# str="this is my first file."
# file=open("jass.txt", "w")
# file.write(str)
# file.close()
# file=open("jass.txt")
# data= file.read()
# print(data)
# file.close()
# j="it is my life."
# file=open("jass.txt", "a")
# file.write(j)
# file.close()
# file=open("jass.txt")
# data= file.readlines()
# print(data)
# file.close()
# import random
# def game():
#     j= random.choice([1,2,3])
#     with open("jass.txt") as f:
#         n = f.read()
#     if (n!=""):
#         n=int(n)
#     else:
#         n=0
#     print(f"your score: {j}")
#     if(j>n):
#         with open("jass.txt", "w") as f:
#             f.write(str(j))
            
#     else:
#         print("try again ")
# game()
# def table(n):
#     table= ""
#     for i in range (11):
#         table +=f"{n}*{i}={n*i}\n"
#     with open(f"table/table_{n}.txt", "w") as f:
#         f.write(table)
# for i in range(2,21):
#     table(i)
    

# n = int(input())
# for i  in range (1, n):
#     print(f"{i**2}")
# class employee():
#     salary= 122.0000
#     lanuage="hindi"
#     @staticmethod
#     def sly():
#         print("hey ia am anishkek.")
#     def __init__(self):
#         print("jaskirat singh")
# anishek= employee()
# anishek.name="anishek "
# anishek.sly()
# print(anishek.salary, anishek.name)
# class programmer:
#     company ="microsoft"
#     def __init__(self, name, salary):
#         self.name=name
#         self.salary= salary
# p= programmer("jass", 125000 )
# print(p.company, p.name, p.salary)
# class cal:
#     @staticmethod
#     def hello():
#         print("hello there")
#     def __init__(self, n):
#         self.n= n
#     def sqaure(self):
#         print(f"{self.n*self.n}")
#     def cube(self):
#         print(f"{self.n*self.n*self.n}")
#     def sqaurer(self):
#         print(f"{self.n**1/2}")
# a= cal(4)
# a.hello()
# a.sqaure()
# a.cube()
# a.sqaurer()/
# from random import randint
# class train:
#     @staticmethod
#     def hello():
#         print("welcome to jass railways")
#     def __init__(self, trainNo):
#         self.trainNo=trainNo
#     def book(self, trainNo, fro, to):
#         print(f"train number:{trainNo} is booked from{fro} to {to}.")
#     def getstatus(self, fro, to ):
#         print(f"train is running succesfully from {fro} to {to}")
#     def getfare(self):
#         print(f"the fare is {randint(5555, 666666)}")
# a =train(1223)
# a.hello()
# a.book("55555", "rajpura", "mohali")
# a.getstatus("rajpura", "mohali")
# a.getfare()
# class twod():
#     def __init__(self,i,j):
#         self.i=i
#         self.j=j
#     def show(self):
#         print(f"the vector are {self.i}i ,{self.j}j ")
# class threed(twod):
#     def __init__(self, i, j,z):
#         super().__init__(i, j)
#         self.z=z
#     def show(self):
#         print(f"the three d vector is {self.i}i, {self.j}j, {self.z}z")
# a= twod(1,2)
# a.show()
# b=threed(1,2,3,)
# b.show()
# opoerator overloading 
# class complex:
#     def __init__(self, i,r):
#         self.i= i
#         self.r= r
#     def __add__(self,c2):
#         return(complex(self.r + c2.r, self.i+ c2.i))
#     def __str__(self):
#         return f"{self.r}+ {self.i}i"
# c2= complex(1,2)
# print(c2)
# class vector:
#     def __init__(self,i,j,k):
#         self.i=i
#         self.j=j
#         self.k=k
#     def __add__(self,other):
#         result = vector(self.i+other.i, self.j+other.j, self.k+other.k)
#         return result
#     def __str__(self):
#         return f"{self.i}x {self.j}y {self.k}z"
# c=vector(1,2,3)
# b=vector(2,3,4)
# print(c + b)
# import random
# n= random.randint(1,100)
# a=-1
# guesses=0
# while(a!=n):
    
#     a=int(input("enter a number: "))
#     if(a>n):
#         print("enter a loweer number.")
#     else:
#         print("higher number. ")
#     guesses+=1
# print(f"you have guessed a right nummber{n} in {guesses}")



# x=int(input())
# s=(input().split())
# n=int(input())
# available={}
# for size in s:
#     available[size]=available.get(size,0)+1
    
# total=0
# for i in range (n):
#     s,price=input().split()
#     if available[s]>0:
#         total+= price
#         available-= 1
# print(total)
#!/bin/python3

n=int(input("enter a numbr: "))
for i in range (n-1):
        print("" * i, end="")
        print("*"*(i-1), end="")
        i+=1