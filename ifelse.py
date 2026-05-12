#Print greatest between two numbers
num1 = int(input("Enter one number"))
num2 = int(input("Enter another number "))
if num1 > num2:
    print(f"{num1} is greater than {num2}")
elif num2 > num1:
    print(f"{num2} is greater than {num1}")
else:
    print("Both numbers are equal.")

#Accept the gender from the user as char and print the msg
gen = input("Please tell your gender as character (M or F)")
if gen == 'M' or gen == 'm':
     print("Good Morining Sir ")
elif gen == 'F' or gen == 'f':
      print("Good Morning Mam")
else:
     print("Good Morning")

#Check Even or Odd
num = int(input("Enter a number:"))
if num%2 == 0:
     print("Even number")
else:
     print("Odd number")

##eap Year
year = int(input("Enter the year"))
if year%100 == 0 and year%400 == 0:
     print("It's a leap year")
elif year%100 != 0 and year%4 ==0:
     print("It's a leap yaer")
else:
     print("Normal Year")

#if-elif
temp = int(input("Enter the tempertature "))
if temp < 0:
     print("Freezing Cold")
elif temp >= 0 and temp < 10:
     print("Very cold")
elif temp >=10 and temp < 20:
     print("Cold")
elif temp >= 20 and temp < 30:
     print("Pleasant")
elif temp >= 30 and temp < 40:
     print("Hot")
elif temp >= 40:
     print("Very Hot")
else:
     print("You are not present in earth")