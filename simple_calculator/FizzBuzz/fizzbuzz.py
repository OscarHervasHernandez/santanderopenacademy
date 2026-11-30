# 
number = int(input("Type the number you want to check: \n"))
#4. print number if number is not multiple of 3, 5 or both
if number % 3 == 0 and number % 5 == 0:
    print("FizzBuzz")
#1. print ""Fizz" if number is multiple of 3
elif number % 3 == 0:
    print("Fizz")
#2. print ""Buzz" if number is multiple of 5    
elif number % 5 == 0:
    print("Buzz")
#3. print ""FizzBuzz" if number is multiple of both    
else:
    print(number)

