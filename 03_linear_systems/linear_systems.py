
class LinearSystems:

    @staticmethod
    def solve(A, b):
        if not A or len(A) != len(b):
            raise ValueError("Invalid system dimensions.")

        rows = len(A)
        cols = len(A[0])

        if any(len(row) != cols for row in A):
            raise ValueError("Matrix must be rectangular.")

        augmented = [
            [float(x) for x in A[i]] + [float(b[i])]
            for i in range(rows)
        ]

        pivot_columns = []
        pivot_row = 0

        # Gaussian elimination
        for col in range(cols):
            if pivot_row >= rows:
                break

            best = max(
                range(pivot_row, rows),
                key=lambda r: abs(augmented[r][col])
            )

            if abs(augmented[best][col]) < 1e-10:
                continue

            augmented[pivot_row], augmented[best] = (
                augmented[best], augmented[pivot_row]
            )

            pivot = augmented[pivot_row][col]

            augmented[pivot_row] = [
                x / pivot for x in augmented[pivot_row]
            ]

            for r in range(rows):
                if r != pivot_row:
                    factor = augmented[r][col]

                    augmented[r] = [
                        augmented[r][j] - factor * augmented[pivot_row][j]
                        for j in range(cols + 1)
                    ]

            pivot_columns.append(col)
            pivot_row += 1

        # Check for inconsistent equations
        for row in augmented:
            if all(abs(x) < 1e-10 for x in row[:cols]):
                if abs(row[cols]) >= 1e-10:
                    return "No solution", None

        # Infinite solutions
        if len(pivot_columns) < cols:
            return "Infinitely many solutions", None

        # Unique solution
        solution = [0.0] * cols

        for i, col in enumerate(pivot_columns):
            solution[col] = augmented[i][cols]

        return "Unique solution", solution

    @staticmethod
    def display_system(A, b):
        for i in range(len(A)):
            terms = " + ".join(
                f"{A[i][j]}x{j + 1}"
                for j in range(len(A[i]))
            )
            print(f"{terms} = {b[i]}")


if __name__ == "__main__":
    A = [
        [2, 1],
        [1, -1]
    ]

    b = [5, 1]

    print("System of equations:")
    LinearSystems.display_system(A, b)

    status, solution = LinearSystems.solve(A, b)

    print("\nStatus:", status)

    if solution is not None:
        print("Solution:", solution)
