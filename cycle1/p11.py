n=int(input("Enter a number:"))
if n<2:
	print(n,"is not prime")
else:
	f=True
	i=2
	while i<n:
		if n%i==0:
			f=False
			break
		i+=1
	if f:
		print(n,"is prime")
	else:
		print(n,"is not prime")
