from calculus.polynomial import PolynomialModel
from calculus.integrator import Integrator


def test_integrator():

    points = [

        (0, 0),
        (1, 1),
        (2, 4),
        (3, 9)
    ]

    poly = PolynomialModel.fit(points)

    result = Integrator.integrate(
        poly,
        0,
        3
    )

    assert result["result"] > 0