from forecasting.predictor import Predictor
from forecasting.anomaly_detector import AnomalyDetector


class QueryExecutor:
    """
    Executes ChronoDB temporal queries.
    """

    def __init__(self, engine):

        self.engine = engine

    def execute_integral_query(
        self,
        entity,
        variable,
        start,
        end
    ):

        return self.engine.query(
            entity,
            variable,
            start,
            end
        )

    def execute_state_query(
        self,
        entity,
        variable,
        t
    ):

        return self.engine.state_at(
            entity,
            variable,
            t
        )

    def execute_prediction_query(
        self,
        entity,
        variable,
        future_time
    ):

        polynomial = (
            self.engine
            .storage
            .load_polynomial(
                entity,
                variable
            )
        )

        if polynomial is None:
            raise ValueError(
                "Function not found"
            )

        return Predictor.predict(
            polynomial,
            future_time
        )

    def execute_anomaly_query(
        self,
        values,
        threshold=500
    ):

        return AnomalyDetector.detect(
            values,
            threshold
        )