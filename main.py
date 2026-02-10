import numpy as np

def rref(A, b):
    for i in range(A.shape[0]):
        if A[i,i]!=0:
            A[i]=A[i]/A[i,i]
            b[i] = b[i]/A[i,i]

    for i in range(min(A.shape[0], A.shape[1])):
        for j in range(A.shape[0]):
            if (i!=j):
                A[j] = A[j] - A[i]*A[j,i]
                b[j] = b[j] - b[i]*A[j,i]

    # now for each free variable i need to make its vector by checking [i,i] = 1
    # or just for each variable take the column vectors, set to the [i,i] to 0 and take the vector ka negative
    for i in range(A.shape[0]):
        if (A[i,i]==1 and np.sum(A[i] != 0)-1 > 0):


    print(A)
    

def main():
    A = np.array([[1, 0, 1],[-2, 1, 0]])
    #A = np.array([[5, 3], [4, 2], [2, 5]])
    B = np.dot(A, A.T)
    eigvals, U = np.linalg.eig(B)
    sig = eigvals**(1/2)
    order = np.argsort(sig)[::-1]

    sig = sig[order]

    U = U[:, order] 

    E = np.zeros(A.shape)

    for i in range(np.min(E.shape)):
        E[i, i] = sig[i]

    V = np.zeros((A.shape[1], A.shape[1]))

    for i in range(min(A.shape[1], len(sig))):
        v = np.dot(A.T, U[:,i]) / sig[i]
        V[:, i] = v

    if A.shape[1] > A.shape[0]:
        for i in range(A.shape[1]-A.shape[0]):
            v = np.random(A.shape[1])


    print(A.shape)
    print(V)




if __name__ == "__main__":
    # main()
    rref(np.array([[1,0,1],[-2,1,0]]), np.array([[0],[0]]))
