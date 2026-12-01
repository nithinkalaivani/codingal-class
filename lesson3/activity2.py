q1 = float(input("Enter the price at which the item was bought: "))
q2=float(input("Enter the price at which item was sold : "))
if q1>q2:
    print("loss")
    print("Loss: ", q1-q2)
elif q1<q2:
    print("profit")
    print ("Profit: ",q2-q1)
else:
    print("no profit no loss")
