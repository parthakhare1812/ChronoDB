from query.ast import QueryAST


class Parser:
    """
    Parses ChronoDB query syntax
    into AST objects.
    """

    @staticmethod
    def parse(tokens):

        if len(tokens) == 0:

            raise ValueError(
                "Empty query"
            )

        command = tokens[0].upper()

        if command == "QUERY":

            return QueryAST(
                command="QUERY",
                entity=tokens[1],
                variable=tokens[2],
                start=float(tokens[3]),
                end=float(tokens[4])
            )

        elif command == "STATE":

            return QueryAST(
                command="STATE",
                entity=tokens[1],
                variable=tokens[2],
                time=float(tokens[3])
            )

        else:

            raise ValueError(
                f"Unknown command: {command}"
            )