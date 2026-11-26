num1=int(input("Enter a number: "))
num2=int(input("Enter a number: ")) 
q3=input ("Enter + to add the numbers that you put or - to subtract them or * to multiply them or / to divide them or put ** to get the power of the" 
" number or put *2 to get the square root of the numbers, but you can only put one of them num 1 or num 2 num 1 is your first number and " 
"num 2 is your second number and only ** and *2. : ")
if q3=='+':
    print("The sum of the numbers is: ",num1+num2)
elif q3=='-':
    print("The difference of the numbers is: ",num1-num2)
elif q3=='*':
    print("The product of the numbers is: ",num1*num2)
elif q3=='/':
    print("The quotient of the numbers is: ",num1/num2)
elif q3=='**num1':
    print("The power of the numbers is: ",num1**num2)
elif q3=='**num2':
    print("The power of the numbers is: ",num2**num1)
elif q3=='*2 num1':
    print("The square of the first number is: ",num1**2)
elif q3=='*2 num2':
    print("The square of the second number is: ",num2**2)
