import time
import uuid


def generate_id():

    return str(uuid.uuid4())


def current_timestamp():

    return time.time()


def pretty_print(title, data):

    print(
        "\n"
        + "=" * 50
    )

    print(title)

    print(
        "=" * 50
    )

    print(data)

    print(
        "=" * 50
    )