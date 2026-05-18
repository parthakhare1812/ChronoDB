import pickle


class Serializer:
    """
    Serializes ChronoDB objects.
    """

    @staticmethod
    def serialize(obj):

        return pickle.dumps(obj)

    @staticmethod
    def deserialize(binary):

        return pickle.loads(binary)