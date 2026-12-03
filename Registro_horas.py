# Nombre completo: Javier Eduardo Acevedo Noguera
# Grupo: 213022_348
# Programa: Horas trabajadas por un equipo
# Código Fuente: Autoría propia

def registar_atributo_recurso(mensaje = "", tipo = "number"):
    """
    Registrar y validar el dato individual de un recurso (nombre, días)

    Args:
        mensaje (str): Nombre a asignar del recurso
        tipo (str): Tipo de dato a validar (string, number)

    Returns:
        str | float: Dato individal validado
    """
    atributo = ""

    while True:

        atributo = input(f"\nIngresa {mensaje}: ")

        if tipo == "number":
            try:
                atributo = float(atributo)
                if atributo >= 1:
                    break
                print(f"Error: El valor de {mensaje} no puede ser menor a 1")
            except ValueError:
                print(f"Error: Ingresa un valor numérico válido para {mensaje} del recurso")
        else:
            if atributo.strip() != "":
                break
            print(f"Error: {mensaje.capitalize()} no puede estar vacío")



    return atributo 

def registar_recurso():
    """
    Registrar el recurso con su nombre y horas de los días de la semana (lunes - viernes)

    Returns:
        list: Lista con el registro del recurso
    """
    nombre = registar_atributo_recurso("el nombre del trabajador", "str")
    lunes = registar_atributo_recurso("las horas trabajadas el lunes")
    martes = registar_atributo_recurso("las horas trabajadas el martes")
    miercoles = registar_atributo_recurso("las horas trabajadas el miercoles")
    jueves = registar_atributo_recurso("las horas trabajadas el jueves")
    viernes = registar_atributo_recurso("las horas trabajadas el viernes")

    print("\nRecurso registrado como:")
    print(f"\nNombre: {nombre}")
    print(f"Horas trabajadas el lunes: {lunes}")
    print(f"Horas trabajadas el martes: {martes}")
    print(f"Horas trabajadas el miércoles: {miercoles}")
    print(f"Horas trabajadas el jueves: {jueves}")
    print(f"Horas trabajadas el viernes: {viernes}")

    return [nombre, lunes, martes, miercoles, jueves, viernes]

def calc_total_horas_recurso(recurso = []):
    """
    Calcular las horas totales semanales (lunes - viernes) de un recurso

    Args:
        recurso (list): Registro del recurso individual
    
    Returns:
        float: Horas totales calculadas del recuso
    """
    horas_totales = 0
    for atributo in recurso:
        if type(atributo) == float:
            horas_totales += atributo
    return horas_totales

def clasificar_jornada_recurso(horas_semanales = 0.0):
    """
    Clasificar la jornada laboral del recurso en base a sus horas semanales totales

    Args:
        horas_semanales (float): Horas totales semanales de un recurso individual
    
    Returns:
        str: Clasificación de la jornada laboral del recurso (Sobretiempo, Horario estándar)
    """
    if horas_semanales > 40:
        return "Sobretiempo"
    else:
        return "Horario estándar"

def main():
    cantidad_recursos = 4
    registro_recursos = []

    print(f"A continuación registra las horas trabajadas de los {cantidad_recursos} trabajadores:")

    for i in range(cantidad_recursos):
        print(f"\nRegistra el {i+1}° recurso:")
        print("——————————————————————————————————————————————————————————")
        registro_recursos.append(registar_recurso())
        print("——————————————————————————————————————————————————————————")

    print("\nCon los datos registrados estos son los resultados:")

    for recurso in registro_recursos:
        horas_totales = calc_total_horas_recurso(recurso)
        clasificacion = clasificar_jornada_recurso(horas_totales)
        print(f"\nEl trabajador con el nombre {recurso[0]}, registro {horas_totales} horas totales semanales, la jornada laboral se clasifica como {clasificacion}")

if __name__ == "__main__":
    main()