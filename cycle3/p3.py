list1=list(input("Enter color for color1(comma):").split(","))
list2=list(input("Enter color for color2(comma):").split(","))
print(list1)
print(list2)
print("Colors in List1 that are not in List2:")
for i in list1:
	if i not in list2:
		print(i)

