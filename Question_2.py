# Question2:
# Rotate a list to the right by k positions.
# Example:
# [1, 2, 3, 4, 5], k = 2 → [4, 5, 1, 2, 3]

list1 = [1, 2, 3, 4, 5]
k = 2
n = len(list1)
k = k % n
list2 = list1[-k:] + list1[:-k]
print(list2)

