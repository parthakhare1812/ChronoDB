import uuid
import time
from threading import Lock


class TransactionManager:
    """
    Handles transaction lifecycle management
    for ChronoDB.

    Features:
    - Begin transaction
    - Commit transaction
    - Rollback transaction
    - Transaction tracking
    - Thread-safe execution
    """

    def __init__(self):

        self.transactions = {}

        self.lock = Lock()

    def begin_transaction(self):

        with self.lock:

            tx_id = str(uuid.uuid4())

            transaction = {
                "tx_id": tx_id,
                "status": "ACTIVE",
                "created_at": time.time(),
                "operations": []
            }

            self.transactions[tx_id] = transaction

            return transaction

    def add_operation(
        self,
        tx_id,
        operation
    ):

        with self.lock:

            if tx_id not in self.transactions:

                raise ValueError(
                    "Transaction not found"
                )

            transaction = self.transactions[tx_id]

            if transaction["status"] != "ACTIVE":

                raise ValueError(
                    "Transaction is not active"
                )

            transaction["operations"].append(
                operation
            )

    def commit_transaction(self, tx_id):

        with self.lock:

            if tx_id not in self.transactions:

                raise ValueError(
                    "Transaction not found"
                )

            transaction = self.transactions[tx_id]

            if transaction["status"] != "ACTIVE":

                raise ValueError(
                    "Only ACTIVE transactions can commit"
                )

            transaction["status"] = "COMMITTED"

            transaction["committed_at"] = (
                time.time()
            )

            return {
                "tx_id": tx_id,
                "status": "COMMITTED"
            }

    def rollback_transaction(self, tx_id):

        with self.lock:

            if tx_id not in self.transactions:

                raise ValueError(
                    "Transaction not found"
                )

            transaction = self.transactions[tx_id]

            transaction["status"] = "ROLLED_BACK"

            transaction["rolled_back_at"] = (
                time.time()
            )

            transaction["operations"] = []

            return {
                "tx_id": tx_id,
                "status": "ROLLED_BACK"
            }

    def get_transaction(self, tx_id):

        return self.transactions.get(tx_id)

    def list_transactions(self):

        return list(
            self.transactions.values()
        )

    def active_transactions(self):

        return [

            tx

            for tx in self.transactions.values()

            if tx["status"] == "ACTIVE"
        ]

    def cleanup_committed_transactions(self):

        with self.lock:

            removable = []

            for tx_id, tx in self.transactions.items():

                if tx["status"] in [
                    "COMMITTED",
                    "ROLLED_BACK"
                ]:

                    removable.append(tx_id)

            for tx_id in removable:

                del self.transactions[tx_id]

            return {
                "removed": len(removable)
            }