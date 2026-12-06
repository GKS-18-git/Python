n=int(input("Enter the limit:"))

a=[]
for i in range(2,n+1):
	f=True
	j=2
	while j<i:
		if i%j==0:
			f=False
			break
		j+=1
	if f:
		a.append(i)
for i in range(0,len(a),2):
	print(a[i])
