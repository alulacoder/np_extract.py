import numpy as np

linear_array = np.array([1,2,3,4,5,6,7,8])

print(linear_array[0:4])
print(linear_array[:7])
print(linear_array[::2])
print(linear_array[::-1])

multi_array = np.array([[1,2,3], [4,5,6], [7,8,9]])
print(multi_array[0:2, 0:1])

k = np.array([1,2,3,4,5,6,7,8])
even_array = k[k % 2 == 1]

print(even_array)


### Task
matrice = np.array([[1,2,3,4,5],[6,7,8,9,10],[11,12,13,14,15],[16,17,18,19,20],[21,22,23,24,25]]) 
print(matrice[1:4, 1:4])

###

bool_array = k[k == 5]
print(bool_array)

# prints index positions
print(k[[2,4,6]])

bool_array2 = k[k<5]
print(bool_array2)

sample_list = [1,2,3,4,5,6,7,8]
for i in range(0, len(sample_list)):
    sample_list[i] += 1

print(sample_list)
sample_array = np.array([1,2,3,4,5,6,7,8])
sample_array += 1
print(sample_array)
sample_array1 = np.array([1,2,3,4,5,6,7,8])
sample_array2 = np.array([1,2,3,4,5,6,7,8])

print(sample_array1 + sample_array2)

matA = np.random.permutation(np.arange(16)).reshape(4,4)
matB = np.random.permutation(np.arange(16)).reshape(4,4)

def solve(k):
    return 2*k + 3

x = np.array([1,2,3,4,5])
y = solve(x)
