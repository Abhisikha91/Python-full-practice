#Accepts an integer and print Hello World n times.
# n=int(input("Enter an integer "))
# for i in range(n):
#     print("Hello World") 

#Print Natural numbers up to n
# n=int(input("Enter Your Number"))
# for i in range(1,n+1):
#     print(i) 

#Reverse for loop print n to 1
# n=int(input("Enter Your Number "))
# for i in range(n,0,-1):
#     print(i)  

#To print table Approach 1
# n=int(input("Enter Your Number "))
# for i in range(n,(n*10)+1,n):
#     print(i)

#To print table Approch 2 in proper table format
# n=int(input("Enter Your Number "))
# for i in range(1,11):
#     print(f"{n}*{i}={n*i}")

#Sum up to n term    
# n=int(input("Enter one integer"))
# sum = 0
# for i in range(1,n):
#     sum = sum + i
# print(f"Your Sum is {sum}")

#fact up to n terms
# n=int(input("Enter one integer"))
# fact = 1
# for i in range(1,n+1):
#     fact = fact * i
# print(f"Factorial of number is {fact}")

#To print the sum of Even and odd number in range separately
# n = int(input("Enter a number"))
# even=0
# odd=0
# for i in range(1,n+1):
#     if i % 2 == 0:
#         even = even + i
#     else: 
#         odd = odd + i
# print(f"Sum of even  number is {even}")
# print(f"The sum of odd number is {odd}")

#To print factor of a number
# n = int(input("Enter a number "))
# for i in range(1,n+1):
#     if n%i == 0:
#         print(i)

#Perfect number - A number whose sum of factor is equal to number itself
# n=int(input("Enter number to be find out to be perfect"))
# sum = 0
# for i in range(1,n):
#     if n % i == 0:
#         sum = sum+i
# print(sum) 
# if sum == n:
#     print("The number is perfect")
# else:
#     print("Not a perfect number")

#check Whether a number is prime or not 
# n=int(input("Enter a number to check whether it is prime or not"))
# count = 0
# for i in range(1,n+1):
#     if i % n == 0:
#         count = count + 1
# if count == 2:
#     print("Your number is prime")
# else:
#     print("Your nuber is not prime")
    
#Reverse of a string
a = "NEHA"
print(a[::-1])
#Reverse of a string(2nd approach)
# a="NEHAPANDA"
# b="Hello"
# for i in range(len(a)-1,-1,-1):
#     b=b  + a[i]
# print(b)

#check string pallindrome 
# a="NAMAN"
# b=""
# for i in range(len(a)-1,-1,-1):
#     b= b  + a[i]
# if b == a:
#     print("pallindrome")
# else:
#     print("Not pallindrome")

#Count all letters,digits and special symbol from a given string
# a = "NEHA98989@#21"
# dig=0
# char=0
# spchar=0
# for i in a:
#     if i.isdigit():
#         dig = dig+1
#     elif i.isalpha():
#         char = char+1
#     else:
#         spchar = spchar+1
# print(f"Total number of digit is {dig}")
# print(f"Total number of Character is {char}")
# print(f"Total number of special character is {spchar}")

#Read Strings method 

#while lopp
#separate each digit of a number and print it in new line
# a = int(input("Enter a number"))
# while a > 0:
#     print(a%10)
#     a=a//10

#To print a reverse of a number
# a=int(input("Enter your number"))
# rev=0
# while a>0:
#     rev= rev*10 +a%10
#     a=a//10
# print(rev)

#PALLINDROME NUMBER
# a=int(input("Enter your number"))
# rev=0
# copy=a
# while a>0: 
#     rev= rev*10 +a%10
#     a=a//10
# if copy == rev:
#     print("Pallindrome Number")
# else:
#     print("Not a pallindrome number")

import random 
num = random.randint(1,100)
tries = 0
while True:
    guess = int(input("Enter a number"))
    if num == guess:
        tries += 1
        print(f"you are right you gussed number at {tries} tries.")
        break
    elif num<guess:
        tries += 1
        print("you should check little lower ")
    elif num>guess:
        tries += 1
        print("you should check little higher")
    else:
        tries = tries + 1
        print("You guessed wrong")
    
