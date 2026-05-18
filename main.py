from core.engine import ChronoDBEngine

from visualization.graph_plotter import (
    GraphPlotter
)

from visualization.timeline_viewer import (
    TimelineViewer
)

from forecasting.predictor import (
    Predictor
)

from forecasting.anomaly_detector import (
    AnomalyDetector
)

from utils.logger import logger


def seed_database(db):

    logger.info(
        "Seeding ChronoDB"
    )

    data = [

        (0, 1000),
        (2, 1400),
        (4, 1800),
        (6, 2500),
        (8, 3100)
    ]

    for t, value in data:

        db.insert(
            entity="user_101",
            variable="balance",
            time=t,
            value=value
        )


def run_queries(db):

    logger.info(
        "Running temporal queries"
    )

    result = db.query(
        entity="user_101",
        variable="balance",
        start=0,
        end=8
    )

    print("\nIntegral Query Result\n")

    print(result)

    state = db.state_at(
        entity="user_101",
        variable="balance",
        t=5
    )

    print("\nState At t=5\n")

    print(state)


def run_prediction(db):

    polynomial = (
        db.storage.load_polynomial(
            "user_101",
            "balance"
        )
    )

    prediction = Predictor.predict(
        polynomial,
        12
    )

    print("\nFuture Prediction\n")

    print(prediction)


def run_anomaly_detection():

    values = [

        100,
        120,
        150,
        160,
        900,
        940
    ]

    anomalies = (
        AnomalyDetector.detect(
            values,
            threshold=400
        )
    )

    print("\nAnomaly Detection\n")

    print(anomalies)


def run_visualization(db):

    polynomial = (
        db.storage.load_polynomial(
            "user_101",
            "balance"
        )
    )

    plotter = GraphPlotter()

    plotter.plot_function(
        polynomial,
        start=0,
        end=10
    )

    plotter.plot_derivative(
        polynomial,
        start=0,
        end=10
    )

    timeline = TimelineViewer()

    values = []

    for t in range(0, 11):

        values.append({

            "time": t,

            "value": polynomial.evaluate(t)
        })

    timeline.show_timeline(
        "user_101",
        "balance",
        values
    )


def main():

    logger.info(
        "ChronoDB Booting"
    )

    db = ChronoDBEngine()

    seed_database(db)

    run_queries(db)

    run_prediction(db)

    run_anomaly_detection()

    run_visualization(db)

    logger.info(
        "ChronoDB Execution Complete"
    )


if __name__ == "__main__":

    main()