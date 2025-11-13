# Question3:
# Given a list and a target sum, return the indices of two numbers that add up to the target.
# Bonus: Do it in O(n) using a dictionary.


list1 = [1,2,3,4,5]
target = 9
for i in range(len(list1)):
    for j in range(i+1, len(list1)):
        if list1[i] + list1[j] == target:
            print([i, j])


