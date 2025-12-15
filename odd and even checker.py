# a checker that will calculate if your reminder is odd or even
number = int(input('enter your number'))
another_number = int(input("enter the number you want to divide with"))
moduler = number % another_number
print("your number is " + str(moduler))
if moduler == 0 :
    print(' it is even')
else :
    print(' it is odd')
