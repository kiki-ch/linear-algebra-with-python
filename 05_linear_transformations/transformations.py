
import math


class LinearTransformations:

    @staticmethod
    def apply(matrix, vector):
        if not matrix or any(len(row) != len(vector) for row in matrix):
            raise ValueError("Incompatible dimensions.")

        return [
            sum(matrix[i][j] * vector[j] for j in range(len(vector)))
            for i in range(len(matrix))
        ]

    @staticmethod
    def scaling(sx, sy):
        return [
            [sx, 0],
            [0, sy]
        ]

    @staticmethod
    def rotation(angle_degrees):
        angle = math.radians(angle_degrees)

        return [
            [math.cos(angle), -math.sin(angle)],
            [math.sin(angle), math.cos(angle)]
        ]

    @staticmethod
    def reflection_x():
        return [
            [1, 0],
            [0, -1]
        ]

    @staticmethod
    def reflection_y():
        return [
            [-1, 0],
            [0, 1]
        ]

    @staticmethod
    def projection_x():
        return [
            [1, 0],
            [0, 0]
        ]

    @staticmethod
    def projection_y():
        return [
            [0, 0],
            [0, 1]
        ]

    @staticmethod
    def shear_x(k):
        return [
            [1, k],
            [0, 1]
        ]

    @staticmethod
    def is_linear(matrix):
        if not matrix:
            return False

        return all(len(row) == len(matrix[0]) for row in matrix)


if __name__ == "__main__":
    vector = [2, 1]

    print("Original vector:", vector)

    rotation = LinearTransformations.rotation(90)
    print("\nRotation by 90 degrees:")
    print(LinearTransformations.apply(rotation, vector))

    scaling = LinearTransformations.scaling(2, 3)
    print("\nScaling:")
    print(LinearTransformations.apply(scaling, vector))

    reflection = LinearTransformations.reflection_x()
    print("\nReflection across X-axis:")
    print(LinearTransformations.apply(reflection, vector))

    projection = LinearTransformations.projection_x()
    print("\nProjection onto X-axis:")
    print(LinearTransformations.apply(projection, vector))

    shear = LinearTransformations.shear_x(2)
    print("\nShear transformation:")
    print(LinearTransformations.apply(shear, vector))
