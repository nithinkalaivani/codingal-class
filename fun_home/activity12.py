q1=str(input("enter the color of the traffic light options (red, yellow, green, flashing red, flashing yellow): "))
if q1=="red":
    print("stop")
elif q1=="yellow":
    print("get ready")
elif q1=="green":
    print("go")
elif q1=="flashing red":
    print("use as a stop sign")
elif q1=="flashing yellow":
    print("yield") 
else:
    print("broken traffic light go with caution")