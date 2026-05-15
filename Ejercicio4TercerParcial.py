for registroid in range(1, 51):
   
    if registroid == 42:
        print("⚠️ Amenaza de seguridad detectada. Deteniendo auditoría.")
        break 
    if registroid % 3 == 0:
        continue  
    
    print(f"Procesando registro ID: {registroid}")
