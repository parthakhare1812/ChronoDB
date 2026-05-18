import numpy as np
from typing import List, Tuple


class PolynomialModel:
    """
    Polynomial function model used for continuous
    temporal state representation.
    """

    def __init__(self, coefficients):

        self.coefficients = coefficients
        self.function = np.poly1d(coefficients)

    @classmethod
    def fit(
        cls,
        points: List[Tuple[float, float]],
        degree: int = 3
    ):

        if len(points) < 2:
            raise ValueError("At least 2 points required")

        x = np.array([p[0] for p in points], dtype=float)
        y = np.array([p[1] for p in points], dtype=float)

        degree = min(degree, len(points) - 1)

        coefficients = np.polyfit(x, y, degree)

        return cls(coefficients)

    def evaluate(self, t: float):

        return float(self.function(t))

    def derivative(self):

        derivative_fn = np.polyder(self.function)

        return PolynomialModel(derivative_fn.coefficients)

    def integrate(self):

        integral_fn = np.polyint(self.function)

        return PolynomialModel(integral_fn.coefficients)

    def coefficients_list(self):

        return self.coefficients.tolist()

    def __call__(self, t):

        return self.evaluate(t)

    def __repr__(self):

        return f"PolynomialModel(coefficients={self.coefficients})"