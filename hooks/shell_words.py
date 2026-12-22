import shlex


def split_words(command):
    lexer = shlex.shlex(command.replace("\\\n", " "), posix=True, punctuation_chars=";|&")
    lexer.whitespace_split = True
    lexer.commenters = ""
    return list(lexer)


def is_separator(word):
    return bool(word) and set(word) <= set(";|&")
