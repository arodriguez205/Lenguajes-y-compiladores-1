import re

def validar_fen(cadena):
    campos = cadena.split(' ')
    if len(campos) != 6:
        return False, "Debe tener exactamente 6 campos"

    tablero, turno, enroque, al_paso, reloj, jugada = campos

    filas = tablero.split('/')
    if len(filas) != 8:
        return False, "El tablero debe tener 8 filas"
    
    for fila in filas:
        suma_casillas = 0
        for char in fila:
            if char.isdigit():
                suma_casillas += int(char) 
            elif char.lower() in 'rnbqkp':
                suma_casillas += 1 
            else:
                return False, f"Carácter inválido en tablero: {char}"
        if suma_casillas != 8:
            return False, "Cada fila debe sumar exactamente 8 casillas"

    if turno not in ['w', 'b']:
        return False, "Turno inválido (debe ser 'w' o 'b')"

    if not re.fullmatch(r'K?Q?k?q?|-', enroque):
        return False, "Formato de enroque inválido"

    if not re.fullmatch(r'[a-h][36]|-', al_paso):
        return False, "Casilla de peón al paso inválida"

    if not (reloj.isdigit() and jugada.isdigit()):
        return False, "Los campos de movimiento deben ser enteros"

    return True, "Notación FEN Válida"

ejemplo = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR b KQkq - 0 1"
es_valido, msj = validar_fen(ejemplo)
print(f"Resultado: {msj}")