def formatearnombre(nombrecompleto):
    partes = nombrecompleto.split()
    partesinvertidas = partes[::-1]
    
    resultado = []

    for palabra in partesinvertidas:
        palabraconpunto = ""
        for letra in palabra:
            palabraconpunto += letra + "."
        resultado.append(palabraconpunto.strip("."))  

    return ' '.join(resultado)

nombreusuario = input("Por favor, ingresa tu nombre completo (Nombre y Apellido): ")
nombreformateado = formatearnombre(nombreusuario)
print(f"Nombre formateado: {nombreformateado}")

