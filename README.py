# B.-Fair-Division
t = int(input())
for _ in range(t):
	n = int(input())
	lst = list(map(int, input().split()))
	lst1 = []
	lst2 = []
	for i in range(n):
		if lst[i] == 1:
			lst1.append(lst[i])
		elif lst[i] == 2:
			lst2.append(lst[i])
	count1 = len(lst1)
	count2 = len(lst2)
	total = count1 + 2 * count2
	if total % 2 != 0:
		print("No")
	else:
		part = total // 2
		if part % 2 == 1 and count1 == 0:
			print("No")
		else:
			print("Yes")
