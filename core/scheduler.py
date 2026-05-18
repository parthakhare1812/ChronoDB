import time
import threading


class Scheduler:
    """
    Lightweight background scheduler
    for ChronoDB maintenance tasks.
    """

    def __init__(self):

        self.jobs = []

    def add_job(
        self,
        function,
        interval_seconds
    ):

        job = {
            "function": function,
            "interval": interval_seconds
        }

        self.jobs.append(job)

    def _run_job(self, job):

        while True:

            try:
                job["function"]()

            except Exception as e:
                print(
                    f"[Scheduler Error] {e}"
                )

            time.sleep(job["interval"])

    def start(self):

        for job in self.jobs:

            thread = threading.Thread(
                target=self._run_job,
                args=(job,),
                daemon=True
            )

            thread.start()

        print(
            "[Scheduler] Started successfully"
        )