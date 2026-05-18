import time


class TimelineViewer:
    """
    Console-based timeline traversal
    system for ChronoDB.
    """

    def __init__(self):

        self.width = 60

    def display_header(self):

        print("\n" + "=" * self.width)

        print(
            " CHRONODB TEMPORAL TIMELINE VIEWER "
            .center(self.width)
        )

        print("=" * self.width)

    def show_timeline(
        self,
        entity,
        variable,
        values
    ):

        self.display_header()

        print(
            f"\nEntity   : {entity}"
        )

        print(
            f"Variable : {variable}\n"
        )

        for item in values:

            timestamp = item["time"]

            value = item["value"]

            print(
                f"[t={timestamp}] "
                f"--> {value}"
            )

            time.sleep(0.1)

        print("\n" + "=" * self.width)

    def smooth_scroll(
        self,
        values
    ):

        self.display_header()

        print(
            "\nContinuous Temporal Traversal\n"
        )

        for item in values:

            print(
                f"Time: {item['time']} "
                f"| "
                f"Value: {item['value']}"
            )

            time.sleep(0.05)

        print("\nTraversal Complete\n")