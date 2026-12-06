a = list(map(int, input("Enter first set of numbers (space separated): ").split()))
b = list(map(int, input("Enter second set of numbers (space separated): ").split()))

if len(a) == len(b):
    print("\nBoth lists have the same number of elements.")
else:
    print("\nBoth lists have different numbers of elements.")

if sum(a) == sum(b):
    print("\nThe sum of both lists is equal.")
else:
    print("\nThe sum of both lists is not equal.")

common = [i for i in a if i in b]
print("\nCommon elements:", common)