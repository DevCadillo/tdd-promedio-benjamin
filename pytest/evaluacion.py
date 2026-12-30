NOTA_MINIMA = 0
NOTA_MAXIMA = 100


def promedio(notas):
    if not notas:
        raise ValueError("La lista de notas no puede estar vacía")

    for nota in notas:
        if not NOTA_MINIMA <= nota <= NOTA_MAXIMA:
            raise ValueError(
                f"La nota {nota} debe estar entre "
                f"{NOTA_MINIMA} y {NOTA_MAXIMA}"
            )

    return round(sum(notas) / len(notas), 2)