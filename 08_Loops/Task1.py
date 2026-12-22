angle1 = int(input("Enter first angle"))
angle2 = int(input("Enter second angle"))
angle3 = int(input("Enter third angle"))

if angle1==angle2 and angle1==angle3:
    print("EQUILATERAL")

elif angle1==angle2 or angle1==angle3 or angle2==angle3:
    print("ISCOCELES")

else:
    print("SCALENE")