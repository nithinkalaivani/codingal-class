number_1=(input("enter a number: "))
number_2=(input("enter a number: "))
number_3=(input("enter a number: "))
if number_1>number_2:
    if number_1>number_3:
        print("number_1 is greater than number_2 and number_3")
    else:
        print("number_3 is greater than number_1 and number_2")
else:
    if number_2>number_3:
        print("number_2 is greater than number_1 and number_3")
    else:
        print("number_3 is greater than number_1 and number_2")