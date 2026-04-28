def atender(fila):
    if len(fila) == 0:
        print('Fila Vazia')
        return fila
    paciente = fila.pop(0)
    print(f'Adentendo {paciente}')
    return fila

def main():
    fila = ['Ana', 'Carlos', 'Beatrz', 'João']
    print(f'Lista inicial {fila}')
    fila = atender(fila)
    print(f'Fila alterada {fila}')
    
main()