from core.engine import ChronoDBEngine


def test_insert_and_query():

    db = ChronoDBEngine()

    db.insert(
        entity="user_1",
        variable="balance",
        time=0,
        value=100
    )

    db.insert(
        entity="user_1",
        variable="balance",
        time=5,
        value=500
    )

    result = db.query(
        entity="user_1",
        variable="balance",
        start=0,
        end=5
    )

    assert "integral" in result