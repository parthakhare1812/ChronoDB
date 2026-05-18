from calculus.polynomial import PolynomialModel
from calculus.integerator import Integrator

from storage.storage_engine import (
    StorageEngine
)

from storage.wal import WAL

from forecasting.predictor import (
    Predictor
)

from forecasting.anomaly_detector import (
    AnomalyDetector
)

from utils.logger import logger


class ChronoDBEngine:
    """
    Core execution engine for ChronoDB.

    Responsibilities:
    - Temporal inserts
    - Polynomial generation
    - Historical integration
    - State reconstruction
    - Forecasting
    - Anomaly detection
    - WAL durability logging
    """

    def __init__(self):

        logger.info(
            "Initializing ChronoDB Engine"
        )

        self.storage = StorageEngine()

        self.integrator = Integrator()

        self.wal = WAL()

    # ======================================================
    # INSERT
    # ======================================================

    def insert(
        self,
        entity: str,
        variable: str,
        time: float,
        value: float
    ):

        logger.info(
            f"Inserting point "
            f"{entity}:{variable}"
        )

        history = self.storage.load_history(
            entity,
            variable
        )

        history.append((time, value))

        history = sorted(
            history,
            key=lambda x: x[0]
        )

        # --------------------------------------------------
        # Handle insufficient points
        # --------------------------------------------------

        if len(history) == 1:

            duplicated = [

                history[0],

                (
                    history[0][0] + 1,
                    history[0][1]
                )
            ]

            polynomial = PolynomialModel.fit(
                duplicated,
                degree=1
            )

        else:

            degree = min(
                3,
                len(history) - 1
            )

            polynomial = PolynomialModel.fit(
                history,
                degree=degree
            )

        # --------------------------------------------------
        # Save to storage
        # --------------------------------------------------

        self.storage.save(
            entity,
            variable,
            history,
            polynomial
        )

        # --------------------------------------------------
        # WAL Logging
        # --------------------------------------------------

        self.wal.log(
            operation="INSERT",
            payload={

                "entity": entity,

                "variable": variable,

                "time": time,

                "value": value
            }
        )

        logger.info(
            f"Insert completed "
            f"for {entity}:{variable}"
        )

        return {

            "status": "success",

            "entity": entity,

            "variable": variable,

            "points": len(history),

            "polynomial_degree": degree
            if len(history) > 1
            else 1
        }

    # ======================================================
    # QUERY
    # ======================================================

    def query(
        self,
        entity: str,
        variable: str,
        start: float,
        end: float
    ):

        logger.info(
            f"Running integral query "
            f"{entity}:{variable}"
        )

        polynomial = (
            self.storage.load_polynomial(
                entity,
                variable
            )
        )

        if polynomial is None:

            raise ValueError(
                "No temporal function found"
            )

        integration_result = (
            self.integrator.integrate(
                polynomial,
                start,
                end
            )
        )

        return {

            "entity": entity,

            "variable": variable,

            "start": start,

            "end": end,

            "integral": integration_result
        }

    # ======================================================
    # STATE RECONSTRUCTION
    # ======================================================

    def state_at(
        self,
        entity: str,
        variable: str,
        t: float
    ):

        logger.info(
            f"Reconstructing state "
            f"at t={t}"
        )

        polynomial = (
            self.storage.load_polynomial(
                entity,
                variable
            )
        )

        if polynomial is None:

            raise ValueError(
                "No temporal function found"
            )

        value = polynomial.evaluate(t)

        return {

            "entity": entity,

            "variable": variable,

            "time": t,

            "value": value
        }

    # ======================================================
    # FORECASTING
    # ======================================================

    def forecast(
        self,
        entity: str,
        variable: str,
        future_time: float
    ):

        logger.info(
            f"Forecasting future state "
            f"for {entity}:{variable}"
        )

        polynomial = (
            self.storage.load_polynomial(
                entity,
                variable
            )
        )

        if polynomial is None:

            raise ValueError(
                "No temporal function found"
            )

        prediction = Predictor.predict(
            polynomial,
            future_time
        )

        return {

            "entity": entity,

            "variable": variable,

            "prediction": prediction
        }

    # ======================================================
    # ANOMALY DETECTION
    # ======================================================

    def detect_anomalies(
        self,
        entity: str,
        variable: str,
        threshold=500
    ):

        logger.info(
            f"Running anomaly detection "
            f"for {entity}:{variable}"
        )

        history = self.storage.load_history(
            entity,
            variable
        )

        if not history:

            return []

        values = [

            point[1]

            for point in history
        ]

        anomalies = (
            AnomalyDetector.detect(
                values,
                threshold
            )
        )

        return {

            "entity": entity,

            "variable": variable,

            "anomalies": anomalies
        }

    # ======================================================
    # FUNCTION INSPECTION
    # ======================================================

    def get_function(
        self,
        entity: str,
        variable: str
    ):

        polynomial = (
            self.storage.load_polynomial(
                entity,
                variable
            )
        )

        if polynomial is None:

            raise ValueError(
                "No polynomial found"
            )

        return {

            "entity": entity,

            "variable": variable,

            "coefficients":
                polynomial.coefficients_list()
        }

    # ======================================================
    # TEMPORAL CURVE GENERATION
    # ======================================================

    def generate_curve(
        self,
        entity: str,
        variable: str,
        start: float,
        end: float,
        step: float = 1
    ):

        polynomial = (
            self.storage.load_polynomial(
                entity,
                variable
            )
        )

        if polynomial is None:

            raise ValueError(
                "No temporal function found"
            )

        points = []

        current = start

        while current <= end:

            points.append({

                "time": current,

                "value":
                    polynomial.evaluate(
                        current
                    )
            })

            current += step

        return points

    # ======================================================
    # DATABASE SUMMARY
    # ======================================================

    def system_summary(self):

        return {

            "engine": "ChronoDB",

            "storage_engine":
                "Polynomial Temporal Storage",

            "integration_engine":
                "Numerical Quadrature",

            "forecasting":
                "Enabled",

            "wal_logging":
                "Enabled"
        }