import os
import json


class PageManager:
    """
    Handles low-level page allocation
    for ChronoDB storage.
    """

    PAGE_DIR = "data/pages"

    def __init__(self):

        os.makedirs(
            self.PAGE_DIR,
            exist_ok=True
        )

    def write_page(
        self,
        page_name,
        data
    ):

        path = (
            f"{self.PAGE_DIR}/"
            f"{page_name}.json"
        )

        with open(path, "w") as f:

            json.dump(
                data,
                f,
                indent=4
            )

        return path

    def read_page(self, page_name):

        path = (
            f"{self.PAGE_DIR}/"
            f"{page_name}.json"
        )

        if not os.path.exists(path):

            return None

        with open(path, "r") as f:

            return json.load(f)

    def delete_page(self, page_name):

        path = (
            f"{self.PAGE_DIR}/"
            f"{page_name}.json"
        )

        if os.path.exists(path):

            os.remove(path)

            return True

        return False