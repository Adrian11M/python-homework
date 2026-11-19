def row_sums(matrix):
    result=[]
    for row in matrix:
        result.append(sum(row))
    return result

def column_sums(matrix):
    result = []
    num_cols = len(matrix[0])
    for col in range(num_cols):
        col_total = 0
        for row in matrix:
            col_total +=row[col]
        result.append(col_total)
    return result

def diagonal(matrix):
    result = []
    limit =min(len(matrix),len(matrix[0]))
    for i in range(limit):
        result.append(matrix[i][i])
    return result

def transpose(matrix):
    result = []
    num_cols = len(matrix[0])
    for col in range(num_cols):
        new_row = []
        for row in matrix:
            new_row.append(row[col])
        result.append(new_row)
    return result

def flatten(matrix):
    result = []
    for row in matrix:
        for value in row:
            result.append(value)
    return result

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]

print(" Matrice 3x3 ")
print(f"Row sums: {row_sums(matrix)}")
print(f"Column sums: {column_sums(matrix)}")
print(f"Diagonal: {diagonal(matrix)}")
print(f"Transpose: {transpose(matrix)}")
print(f"Flatten: {flatten(matrix)}")

matrix = [
    [1, 2, 3],
    [4, 5, 6],
]
print(" Matrice 2x3 ")
print(f"Row sums: {row_sums(matrix)}")
print(f"Column sums: {column_sums(matrix)}")
print(f"Diagonal: {diagonal(matrix)}")
print(f"Transpose: {transpose(matrix)}")
print(f"Flatten: {flatten(matrix)}")