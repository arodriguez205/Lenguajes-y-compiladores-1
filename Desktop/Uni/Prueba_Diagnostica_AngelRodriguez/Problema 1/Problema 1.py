import re

def Clasificacion(expresion):
    # Definición de los patrones (Tokens)
    token_specification = [
        ('NUMERO',    r'\d+(\.\d+)?'),       # Enteros o Reales
        ('OPERANDO',  r'[A-Za-z_][\w]*'),    # No inicia con número, sin espacios
        ('OPERADOR',  r'[+\-*/]'),           # Operadores aritméticos
        ('PAREN_IZQ', r'\('),                # Paréntesis izquierdo
        ('PAREN_DER', r'\)'),                # Paréntesis derecho
        ('ESPACIO',   r'\s+'),               # Saltarse espacios en blanco
        ('ERROR',     r'.'),                 # Cualquier otro caracter
    ]
    
    # Combinar todos los patrones en una expresión regular maestra
    tok_regex = '|'.join('(?P<%s>%s)' % pair for pair in token_specification)
    
    tokens_encontrados = []
    balance = 0
    
    # Escaneo de la cadena
    for mo in re.finditer(tok_regex, expresion):
        kind = mo.lastgroup
        value = mo.group()
        if kind == 'ESPACIO':
            continue
        elif kind == 'PAREN_IZQ':
            balance += 1
        elif kind == 'PAREN_DER':
            balance -= 1
            
        tokens_encontrados.append(f"{kind} {value}")
    
    # Verificación de paréntesis balanceados
    resultado = " ".join(tokens_encontrados)
    if balance == 0:
        resultado += " PARÉNTESIS BALANCEADOS."
    else:
        resultado += " PARÉNTESIS NO BALANCEADOS."
        
    return resultado

# Prueba con el ejemplo del PDF
ejemplo = '100.20 / 32.5 * (1)'
print(f"Salida: {Clasificacion(ejemplo)}")