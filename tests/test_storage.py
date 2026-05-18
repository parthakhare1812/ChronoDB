from storage.storage_engine import (
    StorageEngine
)

from calculus.polynomial import (
    PolynomialModel
)


def test_storage():

    storage = StorageEngine()

    points = [

        (0, 10),
        (1, 20),
        (2, 30)
    ]

    poly = PolynomialModel.fit(points)

    storage.save(
        entity="sensor_1",
        variable="temperature",
        history=points,
        polynomial=poly
    )

    loaded = storage.load_polynomial(
        "sensor_1",
        "temperature"
    )

    assert loaded is not None