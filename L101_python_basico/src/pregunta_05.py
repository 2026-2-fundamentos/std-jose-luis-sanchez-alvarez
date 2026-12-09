import gzip


def pregunta_05():
    """
    Para cada letra de la primera columna (`letter`), encuentre el valor
    máximo y el valor mínimo de la segunda columna (`value`). Retorne una lista
    de tuplas `(letra, máximo, mínimo)` ordenada alfabéticamente por la letra.

    Ejemplo del formato de la respuesta:

        [("A", 9, 2), ("B", 9, 1), ...]
    """

    with gzip.open("data/data.csv.gz", "rt") as file:
        rows = [line.strip().split("\t") for line in file if line.strip()]

    values = {}
    for row in rows:
        values.setdefault(row[0], []).append(int(row[1]))

    return [(letter, max(v), min(v)) for letter, v in sorted(values.items())]
