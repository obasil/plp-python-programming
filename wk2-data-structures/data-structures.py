my_list = []
my_list.append(10) # Append adds a single element ot the end of a list.
my_list.append(20)
my_list.append(30)
my_list.append(40)
my_list.insert(1, 15) # Insert 15 at index 1.
my_list.extend([50, 60, 70]) # Extend adds a sequence to the end of a list.
my_list.pop() # Remove last element. By default, pop removes the last element of the list.
my_list.sort() # Sort the list in ascending order.

print(my_list.index(30)) # Index returns the index of the first occurence of the value.

