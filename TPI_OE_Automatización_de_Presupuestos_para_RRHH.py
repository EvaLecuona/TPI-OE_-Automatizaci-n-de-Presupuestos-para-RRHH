import random

# Simulación de la Base de Datos
base_de_datos_precios = {
    "1": {"nombre": "Juntada de Equipo", "precio_por_persona": 1500},
    "2": {"nombre": "Fin de Año", "precio_por_persona": 2500},
    "3": {"nombre": "Capacitación", "precio_por_persona": 1000}
}

def seleccionar_evento():
    print("\nSolicitud de Evento:")
    print("Tipos de eventos disponibles y valores asignados:")
    for codigo, info in base_de_datos_precios.items():
        print(f"[{codigo}] {info['nombre']} - ${info['precio_por_persona']} por persona")
        
    while True:
        opcion = input("\nSelecciona el número del tipo de evento: ").strip()
        if opcion in base_de_datos_precios:
            return base_de_datos_precios[opcion]
        print("Opción inválida. Por favor, selecciona un número válido del tipo de evento")

def ingresar_entero_positivo(mensaje_input):
    while True:
        try:
            valor = int(input(mensaje_input))
            if valor <= 0:
                print("La cantidad debe ser mayor a cero")
                continue
            return valor
        except ValueError:
            print("Se debe ingresar un número entero válido")

def ingresar_float_positivo(mensaje_input):
    while True:
        try:
            valor = float(input(mensaje_input))
            if valor <= 0:
                print("El presupuesto debe ser un monto mayor a $0")
                continue
            return valor
        except ValueError:
            print("Debe ingresar un monto numérico válido")

def calcular_costo(asistentes, precio_base):
    #Cálculo del costo total basado en la cantidad de empleados que asistiran y el precio por persona del evento seleccionado
    return asistentes * precio_base

def pedir_confirmacion_usuario():
    print(f"\n[Chatbot]: El costo está dentro del presupuesto")
    while True:
        confirmacion = input("Se confirma el registro del evento? (SI/NO): ").strip().upper()
        if confirmacion in ["SI", "NO"]:
            return confirmacion == "SI"
        print("Por favor, responde con 'SI' o 'NO'")

def registrar_evento_exitoso(tipo_evento, asistentes, costo_total):
    id_evento = random.randint(1000, 9999)
    print(f"\n[Chatbot]: Evento registrado correctamente")
    print(f"ID de Evento generado: #{id_evento} para '{tipo_evento}'")   
    # Guardado en el archivo TXT
    with open("eventos_registrados.txt", "a", encoding="utf-8") as archivo:
        archivo.write(f"ID: #{id_evento} | Evento: {tipo_evento} | Asistentes: {asistentes} | Costo Total: ${costo_total}\n")
    print("Se guardó el registro en el archivo 'eventos_registrados.txt'")
    
    print("Fin del proceso. Gracias por usar el chatbot de organización de eventos para RRHH")


def ejecutar_chatbot():
    print("Bienvenido al Chatbot de Organización de Eventos para RRHH")
    continuar_proceso = True
    
    while continuar_proceso:
        evento_seleccionado = seleccionar_evento()
        asistentes = ingresar_entero_positivo("Ingresa la cantidad de asistentes: ")
        presupuesto_evento = ingresar_float_positivo("Ingresa el monto destinado a este evento($): ")

        costo_total = calcular_costo(asistentes, evento_seleccionado["precio_por_persona"])
        print(f"\n[Chatbot]: Costo total estimado: ${costo_total}")

        if costo_total <= presupuesto_evento:
            if pedir_confirmacion_usuario():
                registrar_evento_exitoso(evento_seleccionado["nombre"], asistentes, costo_total)
                continuar_proceso = False
            else:
                print("[Chatbot]: Registro cancelado")
        else:
            print(f"\n[Chatbot]:El costo total (${costo_total}) excede tu presupuesto máximo (${presupuesto_evento})")
            print("[Chatbot]: Vuelve al inicio para ajustar el presupuesto")

# Invocar la función principal para arrancar el programa
if __name__ == "__main__":
    ejecutar_chatbot()