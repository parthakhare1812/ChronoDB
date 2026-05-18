import numpy as np
import matplotlib.pyplot as plt


class GraphPlotter:
    """
    Visualizes ChronoDB continuous
    temporal functions.
    """

    def __init__(self):

        self.figure_size = (12, 6)

    def plot_function(
        self,
        polynomial,
        start=0,
        end=10,
        samples=500,
        title="ChronoDB Function Curve"
    ):

        x = np.linspace(
            start,
            end,
            samples
        )

        y = [
            polynomial.evaluate(v)
            for v in x
        ]

        plt.figure(
            figsize=self.figure_size
        )

        plt.plot(
            x,
            y,
            linewidth=2
        )

        plt.title(title)

        plt.xlabel("Time")

        plt.ylabel("Value")

        plt.grid(True)

        plt.show()

    def compare_functions(
        self,
        functions,
        labels,
        start=0,
        end=10,
        samples=500
    ):

        x = np.linspace(
            start,
            end,
            samples
        )

        plt.figure(
            figsize=self.figure_size
        )

        for fn, label in zip(
            functions,
            labels
        ):

            y = [
                fn.evaluate(v)
                for v in x
            ]

            plt.plot(
                x,
                y,
                label=label
            )

        plt.title(
            "ChronoDB Function Comparison"
        )

        plt.xlabel("Time")

        plt.ylabel("Value")

        plt.legend()

        plt.grid(True)

        plt.show()

    def plot_derivative(
        self,
        polynomial,
        start=0,
        end=10,
        samples=500
    ):

        derivative = (
            polynomial.derivative()
        )

        x = np.linspace(
            start,
            end,
            samples
        )

        y = [
            derivative.evaluate(v)
            for v in x
        ]

        plt.figure(
            figsize=self.figure_size
        )

        plt.plot(
            x,
            y,
            linewidth=2
        )

        plt.title(
            "Derivative Curve"
        )

        plt.xlabel("Time")

        plt.ylabel("Rate of Change")

        plt.grid(True)

        plt.show()