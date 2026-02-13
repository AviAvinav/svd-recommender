import numpy as np

# not rref completely, because I only consider b = 0, though can be easily extended.
def rref(A, b):
    for i in range(min(A.shape[0], A.shape[1])):
        if A[i,i]!=0:
            A[i]=A[i]/A[i,i]
            b[i] = b[i]/A[i,i]

    for i in range(min(A.shape[0], A.shape[1])):
        for j in range(A.shape[0]):
            if (i!=j):
                A[j] = A[j] - A[i]*A[j,i]
                b[j] = b[j] - b[i]*A[j,i]

        S = []

    for i in range(A.shape[1]):
        S.append(-A[:,i])

    if A.shape[1] > A.shape[0]:
        for i in range(len(S)):
            S[i] = np.pad(S[i], pad_width=((0, A.shape[1]-A.shape[0])), mode='constant', constant_values=0)
            S[i][i] = 1
            pass
    elif A.shape[1] < A.shape[0]:
        for i in range(len(S)):
            S[i] = S[i][:A.shape[1]]

    Sf = []
    
    for i in range(len(S)):
        if (np.sum(S[i]==0) != S[i].shape[0]-1):
            Sf.append(S[i])

    if (len(Sf) == 0):
        Sf.append(np.zeros(A.shape[1]))
    return Sf


def main(r):
    # A = np.array([[1, 0, 1],[-2, 1, 0]])
    # A = np.array([[5, 3], [4, 2], [2, 5]])
    # A = np.array([[1, 2], [3, 4], [5, 6]])
    # A = np.array([6,8,5,4, 3, 7,4,2,8,5,6,7]).reshape(3,4)
    import numpy as np

    books = [
        "The Shawshank Redemption",  
        "The Godfather", 
        "Pulp Fiction", 
        "The Dark Knight",
        "Forrest Gump",
        "Fight Club",
        "Inception",
        "The Matrix",
        "Interstellar",
        "Gladiator"
    ]

    # array by chatgpt, from MovieLens 100K
    A = np.array([
        [5,4,5,0,4,5,4,5,5,4],
        [4,5,4,5,5,4,5,4,5,5],
        [5,5,5,4,4,0,5,0,4,4],
        [3,4,3,4,4,3,4,3,4,3],
        [4,5,4,5,4,5,4,5,4,5],
        [2,3,2,3,3,2,3,2,3,2],
        [5,4,0,5,5,5,4,0,5,4],
        [4,4,4,4,4,4,4,4,4,4],
        [5,5,4,5,5,4,5,4,5,5],
        [3,3,3,3,3,3,3,3,3,3],
        [4,5,5,0,4,5,5,5,4,4],
        [1,2,1,2,2,1,2,1,2,1],
        [5,4,4,5,5,4,0,4,5,5],
        [4,3,4,3,4,3,4,3,4,3],
        [5,5,5,5,5,5,5,5,5,5],
        [2,3,2,3,2,3,2,3,2,3],
        [4,4,5,4,4,5,4,5,4,4],
        [3,4,3,4,3,4,3,4,3,4],
        [5,4,5,4,5,4,5,4,5,4],
        [4,5,4,5,4,5,4,5,4,5]
    ])

    # A = np.array([6,8,3,7,8,5]).reshape(3,2)
    B = np.dot(A, A.T)
    eigvals, U = np.linalg.eigh(B)
    tol = 1e-12
    eigvals[eigvals < tol] = 0 # fix for numpy giving very small negative eigens
    sig = eigvals**(1/2)
    order = np.argsort(sig)[::-1]

    sig = sig[order]

    U = U[:, order] 

    E = np.zeros(A.shape)

    for i in range(np.min(E.shape)):
        E[i, i] = sig[i]

    V = np.zeros((A.shape[1], A.shape[1]))

    for i in range(min(A.shape[1], len(sig))):
        # fix for divide by 0
        if sig[i] > tol:
            v = np.dot(A.T, U[:,i]) / sig[i]
        else:
            v = np.zeros(A.shape[1])
        V[:, i] = v

    S = rref(A, np.zeros(A.shape[0]))

    for i in range(len(S)):
        if np.linalg.norm(S[i])!=0:
            S[i]= S[i]/np.linalg.norm(S[i])

    for i in range(min(A.shape[1], len(sig)), V.shape[1]):
        V[:, i] = S[i-min(A.shape[1], len(sig))]


    # print(np.dot(np.dot(U, E), V.T)) A does indeed recover with this

    # New user
    # r = np.array([7, 0, 6, 0])

    psuedo_inv_E = np.linalg.pinv(E)
    z = np.dot(np.dot(r, V), psuedo_inv_E)

    r_new = np.dot(z, np.dot(E, V.T) )
    r_new[r_new<tol] = 0
    for i in range(len(r_new)):
        if r[i] != 0:
            r_new[i] = -1

    d = {}
    for i in range(len(r_new)):
        if r_new[i] > 0:
            d.update({i+1: r_new[i]})
    
    d = dict(sorted(d.items(), key=lambda item: item[1], reverse=True))
    print("Recommended items for user: ")
    i =1
    for key in d.keys():
        print(f"{i}: {books[key-1]}")
        i+=1
    return r_new


if __name__ == "__main__":
    r1 = np.array([5,0,5,0,0,3,5,0,2,0])
    r2 = np.array([0,4,0,5,5,0,5,0,5,5])
    r3 = np.array([5,5,5,0,0,5,5,5,0,0])
    r4 = np.array([3,4,0,0,4,0,4,3,4,0])
    r5 = np.array([4,5,4,5,0,5,4,0,4,5])
    main(r1)
    main(r2)
    main(r3)
    main(r4)
    main(r5)
