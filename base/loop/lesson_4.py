# ложные циклы
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

for row in matrix:  # row = [1,2,3]
    for el in row:  # el = 1
        print(row)
matrix = [
    [1, 2, 3], #0 6
    [4, 5, 6], #1 15
    [7, 8, 9]  #2 23   0 1 2
] # len = 3

for row in range(len(matrix)): # 0,1,2
    if row % 2 != 0:
        for el in matrix[row]: # matrix[1]
            print(el)

matrix = [
    [1, 2, 3], #0 6
    [4, 5, 6], #1 15
    [7, 8, 9]  #2 24
] # len = 3

for i in range(len(matrix)): # 0,1,2
    summ = 0
    for j in range(len(matrix[1])):# matrix [0]
        summ += matrix[i][j]
    print(f"{i+1}: sum = {summ}")