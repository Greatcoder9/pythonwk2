# create an empty list
my_list = []

# append elements
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

# insert 15 at 2nd position (index 1)
my_list.insert(1, 15)

# extend with another list
my_list.extend([50, 60, 70])

# remove the last element
my_list.pop()

# sort in ascending order
my_list.sort()

# print index of 30
print("Index of 30 is:", my_list.index(30))
