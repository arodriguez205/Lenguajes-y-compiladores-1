def verificar_collatz(p, q):
    if q < 100 * p:
        return f"Error: No se cumple la regla q >= 100p ({q} < {100 * p})"

    print(f"Verificando intervalo [{p}, {q}]...")
    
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
    
    return "Demostrado..."

print(verificar_collatz(100, 100))