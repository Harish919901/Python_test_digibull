# Question1:
# Flatten an arbitrarily nested list:
# Example:
# [1, [2, [3, 4], 5], 6] → [1,2,3,4,5,6]

def fun(nested_list):
    flat_list = []
    def flat(i):
        for j in i:
            if isinstance(j, list):
                flat(j)
            else:
                flat_list.append(j)
    
    flat(nested_list)
    return flat_list

list1 = [1, [2, [3, 4], 5], 6]
print(fun(list1))  