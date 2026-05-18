import numpy as np
from scipy.interpolate import interp1d


class Interpolator:
    """
    Continuous interpolation engine
    for sparse temporal points.
    """

    def __init__(self):

        self.function = None

    def fit(
        self,
        points,
        kind="cubic"
    ):

        if len(points) < 2:
            raise ValueError(
                "At least 2 points required"
            )

        x = np.array(
            [p[0] for p in points],
            dtype=float
        )

        y = np.array(
            [p[1] for p in points],
            dtype=float
        )

        self.function = interp1d(
            x,
            y,
            kind=kind,
            fill_value="extrapolate"
        )

        return self

    def evaluate(self, t):

        if self.function is None:
            raise ValueError(
                "Interpolation model not fitted"
            )

        return float(self.function(t))

    def generate_curve(
        self,
        start,
        end,
        samples=200
    ):

        x = np.linspace(start, end, samples)

        y = [
            self.evaluate(v)
            for v in x
        ]

        return {
            "x": x.tolist(),
            "y": y
        }