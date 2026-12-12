q1=float(input("enter the temperater out side"))
if q1<20:
    q2=str(input("is it raining or snowing out side"))
    if q2=="raining" or q2=="snowing":
        print("wear a coat")
    else:
        print("wear a shirt")
else:
        print("wear a shirt")