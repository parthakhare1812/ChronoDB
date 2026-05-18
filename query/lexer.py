import re


class Lexer:
    """
    Tokenizes ChronoDB query language.
    """

    TOKEN_REGEX = r'\".*?\"|\\S+'

    @staticmethod
    def tokenize(query):

        tokens = re.findall(
            Lexer.TOKEN_REGEX,
            query
        )

        cleaned = []

        for token in tokens:

            token = token.strip('"')

            cleaned.append(token)

        return cleaned