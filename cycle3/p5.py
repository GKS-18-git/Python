a=list(map(int,input("Enter Numbers(space):").split()))
print(f'Original List:{a}')
for i in range(len(a)):
	if a[i]>100:
		a[i]="over"
print(a)
