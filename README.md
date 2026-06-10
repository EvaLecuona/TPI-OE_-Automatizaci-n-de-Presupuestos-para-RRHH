# TPI-OE_-Automatizacion-de-Presupuestos-para-RRHH


Este proyecto consiste en un **Chatbot** desarrollado en Python para el Área de Recursos Humanos de la empresa **SueldosBase**. El objetivo es automatizar y optimizar el proceso de solicitud, cálculo de costos y aprobación de presupuestos para eventos corporativos y juntadas de equipo.


## Características del Proyecto

*   **Modularización Eficiente:** Cada tarea identificada en el diagrama de procesos (BPMN) se traduce en una función aislada y específica dentro del código.
*   **Robustez y Manejo de Errores:** Implementación de bloques `try/except` para capturar entradas inválidas del usuario (caracteres no numéricos, montos negativos o valores fuera de rango) garantizando que el sistema no rompa.
*   **Gestión de Estados:** El flujo del bot posee memoria, controlando el progreso del usuario a través de un bucle de control dinámico (`continuar_proceso`).
*   **Persistencia de Datos Real:** Las solicitudes aprobadas que cumplen con las reglas de negocio de la empresa se guardan automáticamente con un ID único aleatorio en un archivo local `eventos_registrados.txt`.


## Stack Tecnológico
*   **Lenguaje:** Python 3.x
*   **Entorno:** Terminal de comandos
*   **Herramientas de Control de Versiones:** Git y GitHub

## Instrucciones de Despliegue y Ejecución

Seguí estos pasos:

### 1. Clonar el Repositorio
Abrí tu terminal o consola de comandos y ejecutá el siguiente comando para clonar el proyecto:
```bash

git clone https://github.com/EvaLecuona/TPI-OE_-Automatizacion-de-Presupuestos-para-RRHH
```
### 2. Navegar al Directorio del Proyecto
```bash
Entrá a la carpeta donde se descargó el código:

Bash
cd UTN-TUPaDProgramacion1
```
### 3. Ejecutar el Chatbot
Iniciá el script de Python corriendo el siguiente comando en la terminal:
```bash
Bash
python main.py

```
### Manual de Uso para usuario RRHH
1. El bot desplegará un menú con las opciones de eventos disponibles y sus precios base por persona. Ingresá el número de la opción que quieras.

2. Colocá la cantidad de empleados que asistirán (ingresar solo números enteros positivos).

3. Ingresa el presupuesto máximo asignado para el evento por la administración.

Si el costo calculado es menor o igual al presupuesto, el bot pedirá confirmación (SI/NO). Al confirmar con SI, se generará un ID único de registro y los datos se guardarán en el archivo eventos_registrados.txt.
