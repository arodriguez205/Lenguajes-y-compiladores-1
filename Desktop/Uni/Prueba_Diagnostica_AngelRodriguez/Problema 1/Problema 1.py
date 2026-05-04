import re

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
    

    tok_regex = '|'.join('(?P<%s>%s)' % pair for pair in token_specification)
    
    tokens_encontrados = []
    balance = 0
    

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
    

    resultado = " ".join(tokens_encontrados)
    if balance == 0:
        resultado += " PARÉNTESIS BALANCEADOS."
    else:
        resultado += " PARÉNTESIS NO BALANCEADOS."
        
    return resultado

ejemplo = '9999.2 + 125 * (2)'
print(f"Salida: {Clasificacion(ejemplo)}")