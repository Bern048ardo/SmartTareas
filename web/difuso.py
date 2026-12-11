from itertools import product


def trapecio(valor, a, b, c, d):
    if valor < a or valor > d:
        return 0.0
    if b <= valor <= c:
        return 1.0
    if valor < b:
        return (valor - a) / (b - a) if b != a else 1.0
    return (d - valor) / (d - c) if d != c else 1.0


def triangulo(valor, a, b, c):
    if valor <= a or valor >= c:
        return 0.0
    if valor == b:
        return 1.0
    if valor < b:
        return (valor - a) / (b - a)
    return (c - valor) / (c - b)


def conjuntos_dias(dias):
    return {
        'corto': trapecio(dias, 0, 0, 2, 5),
        'medio': triangulo(dias, 3, 7, 11),
        'largo': trapecio(dias, 8, 12, 14, 14),
    }


def conjuntos_dificultad(dificultad):
    return {
        'baja': trapecio(dificultad, 1, 1, 2, 5),
        'media': triangulo(dificultad, 3, 5.5, 8),
        'alta': trapecio(dificultad, 6, 9, 10, 10),
    }


def conjuntos_horas(horas):
    return {
        'cortas': trapecio(horas, 1, 1, 2, 4),
        'medias': triangulo(horas, 2, 5, 8),
        'largas': trapecio(horas, 6, 9, 10, 10),
    }


def salida_regla(plazo, dificultad, horas):
    """Puntos para cada una de las 27 combinaciones lingüísticas."""
    dificil = dificultad == 'alta'
    largo = horas == 'largas'
    medio = dificultad == 'media' or horas == 'medias'
    if plazo == 'corto':
        if dificil or largo:
            return 95
        return 80 if medio else 72
    if plazo == 'medio':
        if dificil and largo:
            return 75
        if dificil or largo:
            return 60
        return 50 if medio else 35
    if dificil and largo:
        return 50
    if dificil or largo:
        return 35
    return 25 if medio else 15


def calcular_prioridad(dias_restantes, dificultad, horas_estimadas):
    if not 0 <= dias_restantes <= 14:
        raise ValueError('Los días deben estar entre 0 y 14.')
    if not 1 <= dificultad <= 10 or not 1 <= horas_estimadas <= 10:
        raise ValueError('Dificultad y horas deben estar entre 1 y 10.')

    plazos = conjuntos_dias(dias_restantes)
    dificultades = conjuntos_dificultad(dificultad)
    duraciones = conjuntos_horas(horas_estimadas)
    total = 0.0
    pesos = 0.0
    for (plazo, p), (dificultad_nombre, d), (horas_nombre, h) in product(
        plazos.items(), dificultades.items(), duraciones.items()
    ):
        activacion = min(p, d, h)
        if activacion > 0:
            total += activacion * salida_regla(plazo, dificultad_nombre, horas_nombre)
            pesos += activacion
    if pesos == 0:
        raise ValueError('No hay reglas activas para las entradas.')
    return round(total / pesos)


def clasificar_prioridad(puntos):
    if puntos >= 70:
        return 'Alta'
    if puntos >= 40:
        return 'Media'
    return 'Baja'
