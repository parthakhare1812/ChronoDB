from scipy.integrate import quad


class Integrator:
    """
    Numerical integration engine.
    """

    @staticmethod
    def integrate(function, start: float, end: float):

        if start > end:
            raise ValueError("start must be <= end")

        result, error = quad(function, start, end)

        return {
            "result": result,
            "estimated_error": error,
            "start": start,
            "end": end
        }