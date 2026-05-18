import os
import json
import time


class WAL:
    """
    Write Ahead Log system
    for ChronoDB durability.
    """

    WAL_FILE = "data/wal/wal.log"

    def __init__(self):

        os.makedirs(
            "data/wal",
            exist_ok=True
        )

    def log(
        self,
        operation,
        payload
    ):

        entry = {
            "timestamp": time.time(),
            "operation": operation,
            "payload": payload
        }

        with open(self.WAL_FILE, "a") as f:

            f.write(
                json.dumps(entry)
                + "\n"
            )

    def read_logs(self):

        if not os.path.exists(
            self.WAL_FILE
        ):

            return []

        logs = []

        with open(self.WAL_FILE, "r") as f:

            for line in f:

                logs.append(
                    json.loads(line)
                )

        return logs

    def clear(self):

        open(
            self.WAL_FILE,
            "w"
        ).close()