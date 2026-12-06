a=list(map(int,input("Enter Numbers(space):").split()))
b=[]
for i in a:
	if i%2!=0:
		b.append(i)
print(a)
print("New list without Even Numbers:")
print(b)
