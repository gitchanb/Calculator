#Ask for the first number.
#Ask for the second number.
##Ask which operation (+, -, *, /).
#Display the result.
x=int(input('enter your first number:'))
y=int(input('enter your second number:'))
z=input('which operation you want from +,-,*,/')
if z=='+':
    print(x+y)
elif z=='-':
    print(x-y)
elif z=='*':
    print(x*y)
elif z=='/':
    print(x/y)
elif z== '**':
    print(x**y)