import math
a=int(input("Enter coefficient of x:"))
b=int(input("Enter coefficient of y:"))
c=int(input("Enter constant:"))
d=pow(b,2)-4*a*c
if(d==0):
	r=-b/2*a
	print("Root is",r)
elif (d>0):
	q1=(-b+math.sqrt(d))/(2*a)
	q2=(-b-math.sqrt(d))/(2*a)
	print(q1)
	print(q2)
else:
	print("No Roots")

