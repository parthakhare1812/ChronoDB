import numpy as np


class AnomalyDetector:
    """
    Detects discontinuities and spikes
    in temporal curves.
    """

    @staticmethod
    def detect(values, threshold=500):

        anomalies = []

        for i in range(1, len(values)):

            delta = abs(values[i] - values[i - 1])

            if delta > threshold:

                anomalies.append({
                    "index": i,
                    "delta": delta,
                    "value": values[i]
                })

        return anomalies

    @staticmethod
    def derivative_spike(polynomial, start, end):

        derivative = polynomial.derivative()

        samples = np.linspace(start, end, 100)

        values = [abs(derivative.evaluate(x)) for x in samples]

        return max(values)