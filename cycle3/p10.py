import math
a = int(input("Enter the lower limit: ")) 
b = int(input("Enter the upper limit: "))

list = []

for i in range(a, b + 1):
	if all(int(d) % 2 == 0 for d in str(i)):
		if math.sqrt(i).is_integer(): 
			list.append(i)

print(list)
