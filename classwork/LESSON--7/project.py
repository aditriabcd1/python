lst = ["apple", "guava","mango", "banana","kiwi"]

print("Length of list:",len(lst))
print("First element:", lst[0])
print("Last element:",lst[-1])

lst.append('papaya')
print("Updated list:", lst)

lst.remove('guava')
print("Updated list:", lst)

lst.sort()
print("Sorted list:", lst)

lst.pop(1)
print("Updated list:", lst)

lst.reverse()
print("Reversed list:", lst)

lst = lst*2
print("Multiplication on list:", lst)

lst = lst[2:5] #2,3,4
print("Sliced list:", lst)

lst.clear()
print("Updated list:", lst)


