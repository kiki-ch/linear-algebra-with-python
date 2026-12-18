
class MatrixOperations:

    @staticmethod
    def check_same_dimensions(A, B):
        if len(A) != len(B) or any(
            len(A[i]) != len(B[i]) for i in range(len(A))
        ):
            raise ValueError("Matrices must have the same dimensions.")

    @staticmethod
    def check_rectangular(A):
        if not A or not A[0]:
            raise ValueError("Matrix cannot be empty.")

        if any(len(row) != len(A[0]) for row in A):
            raise ValueError("Matrix must be rectangular.")

    @staticmethod
    def add(A, B):
        MatrixOperations.check_same_dimensions(A, B)

        return [
            [A[i][j] + B[i][j] for j in range(len(A[0]))]
            for i in range(len(A))
        ]

    @staticmethod
    def subtract(A, B):
        MatrixOperations.check_same_dimensions(A, B)

        return [
            [A[i][j] - B[i][j] for j in range(len(A[0]))]
            for i in range(len(A))
        ]

    @staticmethod
    def scalar_multiply(k, A):
        return [[k * x for x in row] for row in A]

    @staticmethod
    def transpose(A):
        MatrixOperations.check_rectangular(A)
        return [list(row) for row in zip(*A)]

    @staticmethod
    def multiply(A, B):
        MatrixOperations.check_rectangular(A)
        MatrixOperations.check_rectangular(B)

        if len(A[0]) != len(B):
            raise ValueError("Incompatible matrix dimensions.")

        result = []

        for i in range(len(A)):
            row = []

            for j in range(len(B[0])):
                value = sum(
                    A[i][k] * B[k][j]
                    for k in range(len(B))
                )
                row.append(value)

            result.append(row)

        return result

    @staticmethod
    def identity(n):
        if n <= 0:
            raise ValueError("Dimension must be positive.")

        return [
            [1 if i == j else 0 for j in range(n)]
            for i in range(n)
        ]

    @staticmethod
    def determinant(A):
        MatrixOperations.check_rectangular(A)

        n = len(A)

        if any(len(row) != n for row in A):
            raise ValueError("Determinant requires a square matrix.")

        if n == 1:
            return A[0][0]

        if n == 2:
            return A[0][0] * A[1][1] - A[0][1] * A[1][0]

        result = 0

        for j in range(n):
            minor = [
                [A[i][k] for k in range(n) if k != j]
                for i in range(1, n)
            ]

            result += ((-1) ** j) * A[0][j] * MatrixOperations.determinant(minor)

        return result

    @staticmethod
    def inverse(A):
        MatrixOperations.check_rectangular(A)

        n = len(A)

        if any(len(row) != n for row in A):
            raise ValueError("Inverse requires a square matrix.")

        augmented = [
            A[i][:] + MatrixOperations.identity(n)[i]
            for i in range(n)
        ]

        for i in range(n):
            pivot = max(range(i, n), key=lambda r: abs(augmented[r][i]))

            if abs(augmented[pivot][i]) < 1e-10:
                raise ValueError("Matrix is not invertible.")

            augmented[i], augmented[pivot] = augmented[pivot], augmented[i]

            divisor = augmented[i][i]
            augmented[i] = [x / divisor for x in augmented[i]]

            for j in range(n):
                if j != i:
                    factor = augmented[j][i]
                    augmented[j] = [
                        augmented[j][k] - factor * augmented[i][k]
                        for k in range(2 * n)
                    ]

        return [row[n:] for row in augmented]


if __name__ == "__main__":
    A = [[1, 2], [3, 4]]
    B = [[5, 6], [7, 8]]

    print("Matrix A:", A)
    print("Matrix B:", B)
    print("Addition:", MatrixOperations.add(A, B))
    print("Subtraction:", MatrixOperations.subtract(A, B))
    print("Multiplication:", MatrixOperations.multiply(A, B))
    print("Transpose:", MatrixOperations.transpose(A))
    print("Identity:", MatrixOperations.identity(2))
    print("Determinant:", MatrixOperations.determinant(A))
    print("Inverse:", MatrixOperations.inverse(A))
