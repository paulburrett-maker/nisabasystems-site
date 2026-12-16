"""Small helpers for writing page text."""


def p(*paras):
    return "".join(f"<p>{x}</p>" for x in paras)


def ul(*items):
    return "<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"


def ol(*items):
    return "<ol>" + "".join(f"<li>{x}</li>" for x in items) + "</ol>"
