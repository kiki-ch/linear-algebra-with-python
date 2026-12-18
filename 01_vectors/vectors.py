
import math


class VectorOperations:

    @staticmethod
    def check_dimensions(u, v):
        if len(u) != len(v):
            raise ValueError("Vectors must have the same dimension.")

    # Basic operations
    @staticmethod
    def add(u, v):
        VectorOperations.check_dimensions(u, v)
        return [u[i] + v[i] for i in range(len(u))]

    @staticmethod
    def subtract(u, v):
        VectorOperations.check_dimensions(u, v)
        return [u[i] - v[i] for i in range(len(u))]

    @staticmethod
    def scalar_multiply(k, u):
        return [k * x for x in u]

    # Dot product
    @staticmethod
    def dot_product(u, v):
        VectorOperations.check_dimensions(u, v)
        return sum(u[i] * v[i] for i in range(len(u)))

    # Cross product (3D vectors only)
    @staticmethod
    def cross_product(u, v):
        if len(u) != 3 or len(v) != 3:
            raise ValueError("Cross product requires 3D vectors.")

        return [
            u[1] * v[2] - u[2] * v[1],
            u[2] * v[0] - u[0] * v[2],
            u[0] * v[1] - u[1] * v[0]
        ]

    # Vector norm
    @staticmethod
    def norm(u):
        return math.sqrt(sum(x ** 2 for x in u))

    # Distance between two vectors
    @staticmethod
    def distance(u, v):
        VectorOperations.check_dimensions(u, v)
        difference = VectorOperations.subtract(u, v)
        return VectorOperations.norm(difference)

    # Normalize a vector
    @staticmethod
    def normalize(u):
        length = VectorOperations.norm(u)

        if length == 0:
            raise ValueError("Cannot normalize a zero vector.")

        return [x / length for x in u]

    # Angle between two vectors (in degrees)
    @staticmethod
    def angle(u, v):
        VectorOperations.check_dimensions(u, v)

        norm_u = VectorOperations.norm(u)
        norm_v = VectorOperations.norm(v)

        if norm_u == 0 or norm_v == 0:
            raise ValueError("Angle is undefined for a zero vector.")

        cosine = VectorOperations.dot_product(u, v) / (norm_u * norm_v)

        cosine = max(-1, min(1, cosine))

        return math.degrees(math.acos(cosine))

    # Check orthogonality
    @staticmethod
    def is_orthogonal(u, v):
        VectorOperations.check_dimensions(u, v)
        return math.isclose(
            VectorOperations.dot_product(u, v),
            0,
            abs_tol=1e-9
        )

    # Projection of u onto v
    @staticmethod
    def projection(u, v):
        VectorOperations.check_dimensions(u, v)

        denominator = VectorOperations.dot_product(v, v)

        if denominator == 0:
            raise ValueError("Cannot project onto a zero vector.")

        coefficient = VectorOperations.dot_product(u, v) / denominator

        return VectorOperations.scalar_multiply(coefficient, v)


# Examples and tests
if __name__ == "__main__":

    u = [2, 3]
    v = [4, 1]

    print("Vector u:", u)
    print("Vector v:", v)

    print("\n--- Basic Operations ---")
    print("Addition:", VectorOperations.add(u, v))
    print("Subtraction:", VectorOperations.subtract(u, v))
    print("Scalar multiplication:", VectorOperations.scalar_multiply(2, u))

    print("\n--- Vector Properties ---")
    print("Dot product:", VectorOperations.dot_product(u, v))
    print("Norm of u:", VectorOperations.norm(u))
    print("Distance:", VectorOperations.distance(u, v))
    print("Angle:", VectorOperations.angle(u, v))

    print("\n--- Geometry ---")
    print("Normalized u:", VectorOperations.normalize(u))
    print("Orthogonal:", VectorOperations.is_orthogonal(u, v))
    print("Projection of u onto v:", VectorOperations.projection(u, v))

    print("\n--- Cross Product (3D) ---")
    a = [1, 0, 0]
    b = [0, 1, 0]

    print("Cross product:", VectorOperations.cross_product(a, b))
