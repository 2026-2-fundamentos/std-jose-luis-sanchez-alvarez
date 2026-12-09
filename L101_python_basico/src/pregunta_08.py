import gzip


def pregunta_08():
    """
    Repita la pregunta 7, pero ahora cada lista de letras debe contener cada
    letra una sola vez y estar ordenada alfabéticamente. Retorne una lista de
    tuplas `(valor, letras)` ordenada por el valor.

    Ejemplo del formato de la respuesta:

        [(0, ["C"]), (1, ["B", "E"]), (2, ["A", "E"]), ...]
    """

    with gzip.open("data/data.csv.gz", "rt") as file:
        rows = [line.strip().split("\t") for line in file if line.strip()]

    letters = {}
    for row in rows:
        letters.setdefault(int(row[1]), set()).add(row[0])

    return [(value, sorted(s)) for value, s in sorted(letters.items())]
