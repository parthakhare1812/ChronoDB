import numpy as np

from calculus.polynomial import PolynomialModel


class Differentiator:
    """
    Handles symbolic and numerical differentiation
    for ChronoDB temporal functions.
    """

    @staticmethod
    def differentiate(polynomial: PolynomialModel):

        derivative_fn = polynomial.derivative()

        return derivative_fn

    @staticmethod
    def instantaneous_rate(
        polynomial: PolynomialModel,
        t: float
    ):

        derivative_fn = polynomial.derivative()

        return {
            "time": t,
            "rate_of_change": derivative_fn.evaluate(t)
        }

    @staticmethod
    def acceleration(
        polynomial: PolynomialModel,
        t: float
    ):

        second_derivative = (
            polynomial
            .derivative()
            .derivative()
        )

        return {
            "time": t,
            "acceleration": second_derivative.evaluate(t)
        }

    @staticmethod
    def sample_derivative_curve(
        polynomial: PolynomialModel,
        start: float,
        end: float,
        samples: int = 100
    ):

        derivative_fn = polynomial.derivative()

        x = np.linspace(start, end, samples)

        y = [
            derivative_fn.evaluate(v)
            for v in x
        ]

        return {
            "x": x.tolist(),
            "y": y
        }