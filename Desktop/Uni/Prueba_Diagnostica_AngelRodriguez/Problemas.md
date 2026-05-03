# Estructura trabajo

### Problema 1
Contiene el código fuente de un analizador léxico que clasifica componentes de expresiones aritméticas.

- **Tokens identificados**: NUMERO, OPERADOR, PAREN_IZQ, PAREN_DER, OPERANDO, ERROR.

- **Funcionalidad**: Valida la estructura de números reales/enteros y el balanceo de paréntesis.

Define las expresiones con los que trabajara regex.
```python

def Clasificacion(expresion):
    token_specification = [
        ('NUMERO',    r'\d+(\.\d+)?'),       
        ('OPERANDO',  r'[A-Za-z_][\w]*'), 
        ('OPERADOR',  r'[+\-*/]'),           
        ('PAREN_IZQ', r'\('),               
        ('PAREN_DER', r'\)'),               
        ('ESPACIO',   r'\s+'),              
        ('ERROR',     r'.'),               
    ]
```

Esta funcion basicamente lo que hace es unir toda esta especificacion de tokens arriba en uno solo.
```python
tok_regex = '|'.join('(?P<%s>%s)' % pair for pair in token_specification)
    
    tokens_encontrados = []
    balance = 0
```

Escanea la cadena de izquierda a derecha, si encuentra un espacio lo ignora y si encuentra un parentesis izquierdo suma 1 si encuentra uno derecho resta 1, asi comprueba que los parentesis esten alineados.
```python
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
```
# Documentacion

http://cheatography.com/mutanclan/cheat-sheets/python-regular-expression-regex/

https://www.rexegg.com/regex-quickstart.php

# Requisitos
- **Python 3.10** o superior.
- Módulo nativo `re` (incluido en la instalación estándar de Python).

# Problema 2
Implementación de un validador sintáctico y semántico para la notación FEN de ajedrez.


- **Validaciones**: Estructura de 6 campos, integridad del tablero 8x8 y formato de enroque/peón al paso.


Aca se definen y se validan los 6 campos que lleva el FEN
```python

def validar_fen(cadena):
    campos = cadena.split(' ')
    if len(campos) != 6:
        return False, "Debe tener exactamente 6 campos"

    tablero, turno, enroque, al_paso, reloj, jugada = campos

```

Valida que el tablero tenga 8 filas

```python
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
```

Aqui es donde ocurre la magia con el regEx, donde se define cuales son las letras y parametros especificos se trata
```python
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
```

# Documentacion

http://cheatography.com/mutanclan/cheat-sheets/python-regular-expression-regex/

https://www.rexegg.com/regex-quickstart.php

# Requisitos
- **Python 3.10** o superior.
- Módulo nativo `re` (incluido en la instalación estándar de Python).



# Problema 3
Verificación de la conjetura en un intervalo cerrado [p, q].

- **Restricción**: Se aplicala regla de validación q >= 100p 


Valida que la condicion se cumpla
```python
if q >= 100 * p:
        return f"Error: No se cumple la regla q >= 100p ({q} >= {100 * p})"

    print(f"Verificando intervalo [{p}, {q}]...")

```


Aca es un for sencillo donde valida si el numero es par o impar y realiza la formula de collartz para al final juntar todos los resultados
```python

 for n in range(p, q + 1):
        original_n = n
        secuencia = [str(n)]
        
        while n > 1:
            if n % 2 == 0:
                n = n // 2  
            else:
                n = 3 * n + 1  
            secuencia.append(str(n))
        
        print(f"n = {original_n}: {' -> '.join(secuencia)}")

```

### Requisitos
- **Python 3.10** o superior.

