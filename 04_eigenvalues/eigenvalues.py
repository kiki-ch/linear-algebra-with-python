
import numpy as np


class EigenvalueAnalysis:

    @staticmethod
    def check_square(A):
        if len(A.shape) != 2 or A.shape[0] != A.shape[1]:
            raise ValueError("Matrix must be square.")

    @staticmethod
    def characteristic_polynomial(A):
        A = np.array(A, dtype=float)
        EigenvalueAnalysis.check_square(A)

        return np.poly(A)

    @staticmethod
    def calculate_eigenvalues(A):
        A = np.array(A, dtype=float)
        EigenvalueAnalysis.check_square(A)

        return np.linalg.eigvals(A)

    @staticmethod
    def calculate_eigenvectors(A):
        A = np.array(A, dtype=float)
        EigenvalueAnalysis.check_square(A)

        values, vectors = np.linalg.eig(A)

        return values, vectors

    @staticmethod
    def diagonalize(A):
        A = np.array(A, dtype=float)
        EigenvalueAnalysis.check_square(A)

        values, vectors = np.linalg.eig(A)

        if np.linalg.matrix_rank(vectors) < A.shape[0]:
            return None, None

        P = vectors
        D = np.diag(values)

        return P, D


if __name__ == "__main__":
    A = [
        [4, 1],
        [2, 3]
    ]

    print("Matrix A:")
    print(A)

    print("\nCharacteristic polynomial:")
    print(EigenvalueAnalysis.characteristic_polynomial(A))

    print("\nEigenvalues:")
    print(EigenvalueAnalysis.calculate_eigenvalues(A))

    values, vectors = EigenvalueAnalysis.calculate_eigenvectors(A)

    print("\nEigenvectors:")
    print(vectors)

    P, D = EigenvalueAnalysis.diagonalize(A)

    print("\nDiagonalization:")

    if P is not None:
        print("P:")
        print(P)
        print("D:")
        print(D)
        print("Verification P @ D @ inverse(P):")
        print(P @ D @ np.linalg.inv(P))
    else:
        print("The matrix is not diagonalizable.")
