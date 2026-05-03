import re

def validar_fen(cadena):
    # Separar los 6 campos requeridos por la norma FEN
    campos = cadena.split(' ')
    if len(campos) != 6:
        return False, "Debe tener exactamente 6 campos"

    tablero, turno, enroque, al_paso, reloj, jugada = campos

    # 1. Validar Tablero (8 filas separadas por /)
    filas = tablero.split('/')
    if len(filas) != 8:
        return False, "El tablero debe tener 8 filas"
    
    for fila in filas:
        suma_casillas = 0
        for char in fila:
            if char.isdigit():
                suma_casillas += int(char) # Espacios vacíos
            elif char.lower() in 'rnbqkp':
                suma_casillas += 1 # Piezas
            else:
                return False, f"Carácter inválido en tablero: {char}"
        if suma_casillas != 8:
            return False, "Cada fila debe sumar exactamente 8 casillas"

    # 2. Validar Turno
    if turno not in ['w', 'b']:
        return False, "Turno inválido (debe ser 'w' o 'b')"

    # 3. Validar Enroque
    if not re.fullmatch(r'K?Q?k?q?|-', enroque):
        return False, "Formato de enroque inválido"

    # 4. Validar Peón al paso
    if not re.fullmatch(r'[a-h][36]|-', al_paso):
        return False, "Casilla de peón al paso inválida"

    # 5 y 6. Validar Números (Reloj y Jugada)
    if not (reloj.isdigit() and jugada.isdigit()):
        return False, "Los campos de movimiento deben ser enteros"

    return True, "Notación FEN Válida"

# Ejemplo de prueba (Posición inicial del ajedrez)
ejemplo = "rnbqkbnr/pppppppp/8/8/4P3/8/PPPP1PPP/RNBQKBNR b KQkq e3 0 1"
es_valido, msj = validar_fen(ejemplo)
print(f"Resultado: {msj}")