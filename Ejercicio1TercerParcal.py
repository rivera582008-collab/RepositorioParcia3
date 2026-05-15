
etiqueta = input("Ingrese la etiqueta de rastreo (formato AÑO-CATEGORÍA-PAÍS), ejemplo (2024 TECNOLOGIA SV): ").strip().upper()

if not etiqueta or etiqueta == "":
    print("Error: La etiqueta de rastreo está vacía.")
else:
    categoria = etiqueta[5:15]
    print(f"Categoría: {categoria}")

    pais = etiqueta[-2:] 
    print(f"País: {pais}")

    
    resultado = "Ruta Local" if pais == "SV" else "Ruta Internacional"
    print(resultado)

