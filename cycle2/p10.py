n=int(input("Enter the limit:"))
l=[]
i=1
for i in range(1, n+1):
	sum=0
	a=i
	while a>0:
		r=a%10
		a=a//10
		sum+=r
	if sum>1:
		f=True
		for j in range(2,sum):
			if sum%j==0:
				f=False
				break
		if f:
			print(f'{i} = {sum}')
