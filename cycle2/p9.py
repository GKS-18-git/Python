a=int(input("Enter the Lower limit:"))
b=int(input("Enter the Upper limit:"))
if a>b:
	print("Invalid Entry")
else:
	sum=0
	for a in range(a,b+1):
		if a%6==0 and a%4!=0:
			print(a)
			sum+=a
	print(sum)

