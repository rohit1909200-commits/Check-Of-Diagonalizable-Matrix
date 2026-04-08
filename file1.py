import numpy as np
from sympy import Matrix

def check_diag_matrix():
    # TODO 1: Input the matrix as per the user's.
    n = int(input("Enter the order of the square matrix: "))
    """define them globally"""
    global arr,values,eigen_vectors
    flag = True
    
    arr = np.zeros((n,n), dtype = 'int64')
    print(arr)

    print("Enter the matrix row by row:")

    for i in range(n):
        for j in range(n):
            arr[i,j] = int(input(f"Enter the element for arr[{i}][{j}]: "))

    print(f"The array formed is: {arr}")

    #TODO 2: Find the eigen values...
    # print(np.linalg.det(arr))
    values, eigen_vectors = np.linalg.eig(arr)
    print(f"The eigen values are: {values}")
    
    if (len(set(values)) == 3):
        return flag

    #TODO 3: Using eigen values to find the eigen vectors.
    I = np.identity(n)
    for lam in values:
        result = arr - lam*I
        print(f"The matrix A - {lam}I = {result}")

    print("\n Eigenvectors matrix:\n", eigen_vectors)


    #TODO 4: Checking of diagonisable...

    AM_dic = {}
    for lam in values:
        lam = round(lam,5)
        if lam in AM_dic:
            AM_dic[lam] += 1
        else:
            AM_dic[lam] = 1
    print("\n"*4)
    print(f"The AM for the matrix be: {AM_dic}")

    GM_dic = {}
    for lam in values:
        lam = round(lam,5)
        result = arr - lam*I
        M = Matrix(result)
        null1 = M.nullspace()
        print(f"Alter important to find the eigen vector for {lam}: {null1}")
        
        if lam not in GM_dic:
            GM_dic[lam] = len(null1)
    print(f"The GM for the matrix be: {GM_dic}")

    for am_values,gm_values in zip(AM_dic.items(),GM_dic.items()):
        if am_values == gm_values:
            continue
        else:
            flag = False
    return flag

f = check_diag_matrix()
if f == False:
    print(f"The given matrix {arr} is not diagonisable..")
else:
    print(f"The given matrix {arr} is diagonisable..")
    p = eigen_vectors
    d = np.diag(values)
    p_inv = np.linalg.inv(p)
    print(f"The Matrix (P D P-1): {p@d@p_inv}")
    
