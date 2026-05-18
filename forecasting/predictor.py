class Predictor:
    """
    Future temporal state predictor.
    """

    @staticmethod
    def predict(polynomial, future_time):

        value = polynomial.evaluate(future_time)

        return {
            "future_time": future_time,
            "predicted_value": value
        }