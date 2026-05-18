import os
import json
import pickle
from typing import List, Tuple

from calculus.polynomial import PolynomialModel


class StorageEngine:

    BASE_DIR = "data/pages"

    def __init__(self):

        os.makedirs(self.BASE_DIR, exist_ok=True)

    def _history_path(self, entity, variable):

        return f"{self.BASE_DIR}/{entity}_{variable}_history.json"

    def _function_path(self, entity, variable):

        return f"{self.BASE_DIR}/{entity}_{variable}_function.pkl"

    def save(
        self,
        entity: str,
        variable: str,
        history: List[Tuple[float, float]],
        polynomial: PolynomialModel
    ):

        history_path = self._history_path(entity, variable)

        with open(history_path, "w") as f:
            json.dump(history, f)

        function_path = self._function_path(entity, variable)

        with open(function_path, "wb") as f:
            pickle.dump(polynomial, f)

    def load_history(self, entity, variable):

        history_path = self._history_path(entity, variable)

        if not os.path.exists(history_path):
            return []

        with open(history_path, "r") as f:
            return json.load(f)

    def load_polynomial(self, entity, variable):

        function_path = self._function_path(entity, variable)

        if not os.path.exists(function_path):
            return None

        with open(function_path, "rb") as f:
            return pickle.load(f)