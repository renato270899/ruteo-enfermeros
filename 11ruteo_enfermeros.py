
from dataclasses import dataclass


# ============================================================
# 1. ESTRUCTURAS DE DATOS
# ============================================================

@dataclass


class Enfermero:
    id: str
    nombre: str
    especialidad:str
    ubicacion_inicial: str
    hora_inicio: int
    hora_fin: int


@dataclass
class Paciente:
    id: str
    ubicacion: str
    servicio: str
    hora_apertura: int
    hora_cierre: int
    duracion: int
    prioridad: str


# ============================================================
# 2. FUNCIONES PARA MANEJAR HORARIOS
# ============================================================

def convertir_hora(hora):
    """Convierte HH:MM a minutos desde medianoche."""
    h, m = map(int, hora.split(":"))
    return h * 60 + m


def mostrar_hora(minutos):
    """Convierte minutos desde medianoche a HH:MM."""
    horas = minutos // 60
    minutos_restantes = minutos % 60
    return f"{horas:02d}:{minutos_restantes:02d}"


# ============================================================
# 3. DATOS DE LOS ENFERMEROS
# ============================================================

enfermeros = [

    Enfermero(
        id="E1",
        nombre="Ana",
        especialidad="Enfermería general",
        ubicacion_inicial="Hospital Jorge Voto Bernales, Santa Anita",
        hora_inicio=convertir_hora("08:00"),
        hora_fin=convertir_hora("16:00")
    ),

    Enfermero(
        id="E2",
        nombre="Luis",
        especialidad="Manejo de heridas y úlceras",
        ubicacion_inicial="Hospital Carlos Alcantara Butterfield, La Molina",
        hora_inicio=convertir_hora("08:00"),
        hora_fin=convertir_hora("16:00")
    ),

    Enfermero(
        id="E3",
        nombre="Maria",
        especialidad="Enfermería general",
        ubicacion_inicial="Clinica San Pablo, Av. El Polo 789, Surco",
        hora_inicio=convertir_hora("08:00"),
        hora_fin=convertir_hora("16:00")
    )
]


# ============================================================
# 4. DATOS DE LOS PACIENTES
# ============================================================

pacientes = [

    Paciente(
        "P1",
        "Av. Los Ruiseñores 465, Santa Anita",
        "Curación de herida postquirúrgica",
        convertir_hora("08:00"),
        convertir_hora("10:00"),
        40,
        "Alta"
    ),

    Paciente(
        "P2",
        "Av. Francisco Bolognesi 282, Urb. Los Ficus, Santa Anita",
        "Control de glucosa e insulina",
        convertir_hora("08:00"),
        convertir_hora("09:30"),
        20,
        "Alta"
    ),

    Paciente(
        "P3",
        "Av. San Martin 1320, Santa Clara, Ate",
        "Cambio de sonda vesical",
        convertir_hora("09:00"),
        convertir_hora("12:00"),
        30,
        "Alta"
    ),

    Paciente(
        "P4",
        "Alcanfores 380, Ate",
        "Control de signos vitales",
        convertir_hora("08:30"),
        convertir_hora("12:00"),
        20,
        "Baja"
    ),

    Paciente(
        "P5",
        "C. Colmenares 211, La Molina 15024",
        "Antibiótico intramuscular",
        convertir_hora("10:00"),
        convertir_hora("12:00"),
        25,
        "Media"
    ),

    Paciente(
        "P6",
        "Durero 490, San Borja",
        "Curación de úlcera",
        convertir_hora("10:00"),
        convertir_hora("15:00"),
        25,
        "Baja"
    ),

    Paciente(
        "P7",
        "Doña Maria 130 Urb., Santiago de Surco 15049",
        "Curación de herida postquirúrgica",
        convertir_hora("11:00"),
        convertir_hora("15:00"),
        45,
        "Alta"
    ),

    Paciente(
        "P8",
        "Jr. Santo Cristo 102 / Av. Jorge Chavez 1659, Surco",
        "Control de signos vitales",
        convertir_hora("12:00"),
        convertir_hora("16:00"),
        25,
        "Media"
    )
]


# ============================================================
# 5. TIEMPOS DE TRASLADO ENFERMERO-PACIENTE
# ============================================================

tiempos_inicio = {

    "E1": {
        "P1": 9,
        "P2": 12,
        "P3": 22,
        "P4": 14,
        "P5": 26,
        "P6": 35,
        "P7": 45,
        "P8": 50
    },

    "E2": {
        "P1": 16,
        "P2": 18,
        "P3": 26,
        "P4": 18,
        "P5": 22,
        "P6": 35,
        "P7": 50,
        "P8": 50
    },

    "E3": {
        "P1": 26,
        "P2": 24,
        "P3": 40,
        "P4": 40,
        "P5": 18,
        "P6": 14,
        "P7": 28,
        "P8": 35
    }
}


# ============================================================
# 6. TIEMPOS DE TRASLADO PACIENTE-PACIENTE
# ============================================================

tiempos_entre = {

    "P1": {
        "P2": 4,
        "P3": 28,
        "P4": 20,
        "P5": 24,
        "P6": 30,
        "P7": 40,
        "P8": 50
    },

    "P2": {
        "P1": 4,
        "P3": 30,
        "P4": 22,
        "P5": 26,
        "P6": 28,
        "P7": 40,
        "P8": 50
    },

    "P3": {
        "P1": 35,
        "P2": 35,
        "P4": 12,
        "P5": 45,
        "P6": 55,
        "P7": 65,
        "P8": 70
    },

    "P4": {
        "P1": 28,
        "P2": 28,
        "P3": 12,
        "P5": 40,
        "P6": 50,
        "P7": 60,
        "P8": 65
    },

    "P5": {
        "P1": 28,
        "P2": 30,
        "P3": 45,
        "P4": 35,
        "P6": 28,
        "P7": 40,
        "P8": 50
    },

    "P6": {
        "P1": 22,
        "P2": 20,
        "P3": 35,
        "P4": 35,
        "P5": 24,
        "P7": 22,
        "P8": 30
    },

    "P7": {
        "P1": 45,
        "P2": 45,
        "P3": 65,
        "P4": 65,
        "P5": 45,
        "P6": 30,
        "P8": 12
    },

    "P8": {
        "P1": 55,
        "P2": 55,
        "P3": 70,
        "P4": 70,
        "P5": 50,
        "P6": 40,
        "P7": 9
    }
}


# ============================================================
# 7. FUNCION DE FACTIBILIDAD
# ============================================================

def puede_atender(enfermero, paciente, hora_llegada):
    """
    Comprueba si una visita respeta la ventana
    de atención y la jornada del enfermero.
    """

    hora_inicio = max(
        hora_llegada,
        paciente.hora_apertura
    )

    hora_fin = hora_inicio + paciente.duracion

    return (
        hora_fin <= paciente.hora_cierre
        and hora_fin <= enfermero.hora_fin
    )


# ============================================================
# 8. CALCULAR UNA VISITA
# ============================================================

def calcular_visita(
    enfermero,
    paciente,
    hora_salida,
    tiempo_traslado
):
    """
    Calcula la llegada, inicio y finalización
    de una visita domiciliaria.
    """

    hora_llegada = hora_salida + tiempo_traslado

    # Si llega antes de la apertura, espera.
    hora_inicio = max(
        hora_llegada,
        paciente.hora_apertura
    )

    hora_fin = hora_inicio + paciente.duracion

    factible = puede_atender(
        enfermero,
        paciente,
        hora_llegada
    )

    return {
        "hora_llegada": hora_llegada,
        "hora_inicio": hora_inicio,
        "hora_fin": hora_fin,
        "factible": factible
    }


# ============================================================
# 9. OBTENER OPCIONES FACTIBLES
# ============================================================

def obtener_opciones_factibles(
    enfermeros,
    pacientes,
    ubicaciones_actuales,
    horas_disponibles,
    pacientes_atendidos
):
    """
    Genera las combinaciones enfermero-paciente
    que cumplen las restricciones.
    """

    opciones = []

    for enfermero in enfermeros:

        ubicacion_actual = ubicaciones_actuales[
            enfermero.id
        ]

        hora_actual = horas_disponibles[
            enfermero.id
        ]

        for paciente in pacientes:

            # No repetir pacientes atendidos.
            if paciente.id in pacientes_atendidos:
                continue

            # Primera visita: enfermero-paciente.
            if ubicacion_actual == enfermero.ubicacion_inicial:

                tiempo_traslado = tiempos_inicio[
                    enfermero.id
                ][paciente.id]

            # Siguientes visitas: paciente-paciente.
            else:

                tiempo_traslado = tiempos_entre[
                    ubicacion_actual
                ][paciente.id]

            resultado = calcular_visita(
                enfermero,
                paciente,
                hora_actual,
                tiempo_traslado
            )

            if resultado["factible"]:

                opciones.append({

                    "enfermero": enfermero.id,

                    "paciente": paciente.id,

                    "tiempo_traslado": tiempo_traslado,

                    "hora_llegada": resultado["hora_llegada"],

                    "hora_inicio": resultado["hora_inicio"],

                    "hora_fin": resultado["hora_fin"],

                    "prioridad": paciente.prioridad
                })

    return opciones


# ============================================================
# 10. VALIDACION DEL DATASET
# ============================================================

print("===== VALIDACION DEL DATASET =====")

print("Cantidad de enfermeros:", len(enfermeros))
print("Cantidad de pacientes:", len(pacientes))

cantidad_inicio = sum(
    len(destinos)
    for destinos in tiempos_inicio.values()
)

cantidad_entre = sum(
    len(destinos)
    for destinos in tiempos_entre.values()
)

print("Tiempos enfermero-paciente:", cantidad_inicio)
print("Tiempos paciente-paciente:", cantidad_entre)

# Comprobaciones automáticas.
assert len(enfermeros) == 3
assert len(pacientes) == 8
assert cantidad_inicio == 24
assert cantidad_entre == 56

# Comprobar que las matrices estén completas.
assert all(
    len(tiempos_inicio[e.id]) == len(pacientes)
    for e in enfermeros
)

assert all(
    len(tiempos_entre[p.id]) == len(pacientes) - 1
    for p in pacientes
)

print("\nDataset cargado correctamente.")


# ============================================================
# 11. ALGORITMO VORAZ
# ============================================================

def algoritmo_voraz():
    """
    Construye una solución mediante un algoritmo voraz.

    Criterio:
    Seleccionar en cada iteración la opción factible
    con el menor tiempo de traslado inmediato.

    No explora combinaciones alternativas ni retrocede.
    """

    # Ubicación inicial de cada enfermero.
    ubicaciones_actuales = {
        enfermero.id: enfermero.ubicacion_inicial
        for enfermero in enfermeros
    }

    # Hora de disponibilidad de cada enfermero.
    horas_disponibles = {
        enfermero.id: enfermero.hora_inicio
        for enfermero in enfermeros
    }

    # Pacientes ya atendidos.
    pacientes_atendidos = set()

    # Rutas individuales.
    rutas = {
        enfermero.id: []
        for enfermero in enfermeros
    }

    # Repetir mientras existan pacientes pendientes.
    while len(pacientes_atendidos) < len(pacientes):

        # Obtener todas las opciones factibles.
        opciones = obtener_opciones_factibles(
            enfermeros,
            pacientes,
            ubicaciones_actuales,
            horas_disponibles,
            pacientes_atendidos
        )

        # Si no hay opciones factibles, finalizar.
        if not opciones:
            break

        # CRITERIO VORAZ:
        # Elegir el menor tiempo de traslado inmediato.
        mejor_opcion = min(
            opciones,
            key=lambda opcion: opcion["tiempo_traslado"]
        )

        # Identificar enfermero y paciente.
        enfermero_id = mejor_opcion["enfermero"]
        paciente_id = mejor_opcion["paciente"]

        # Registrar la visita.
        rutas[enfermero_id].append(mejor_opcion)

        # Actualizar ubicación del enfermero.
        ubicaciones_actuales[enfermero_id] = paciente_id

        # Actualizar disponibilidad.
        horas_disponibles[enfermero_id] = (
            mejor_opcion["hora_fin"]
        )

        # Registrar paciente atendido.
        pacientes_atendidos.add(paciente_id)

    return rutas


# ============================================================
# 12. EJECUCION DEL ALGORITMO VORAZ
# ============================================================
import time

if __name__ == "__main__":

    inicio_voraz = time.perf_counter()

    rutas_voraz = algoritmo_voraz()

    fin_voraz = time.perf_counter()

    tiempo_ejecucion_voraz = fin_voraz - inicio_voraz

    # Aquí continúa la presentación de resultados


# ============================================================
    # 13. MOSTRAR SOLUCION VORAZ
    # ============================================================

    print("\n===== SOLUCION VORAZ =====")

    for enfermero_id, ruta in rutas_voraz.items():

        print(f"\n{enfermero_id}:")

        if not ruta:
            print("  Sin pacientes asignados.")
            continue

        for visita in ruta:

            print(
                f"  {visita['paciente']} | "
                f"Prioridad: {visita['prioridad']} | "
                f"Traslado: {visita['tiempo_traslado']} min | "
                f"Llegada: {mostrar_hora(visita['hora_llegada'])} | "
                f"Inicio: {mostrar_hora(visita['hora_inicio'])} | "
                f"Fin: {mostrar_hora(visita['hora_fin'])}"
            )


    # ============================================================
    # 14. RESUMEN DE RESULTADOS DEL VORAZ
    # ============================================================

    pacientes_asignados = [
        visita["paciente"]
        for ruta in rutas_voraz.values()
        for visita in ruta
    ]

    total_atendidos = len(pacientes_asignados)

    total_traslado = sum(
        visita["tiempo_traslado"]
        for ruta in rutas_voraz.values()
        for visita in ruta
    )

    total_atencion = sum(
        visita["hora_fin"] - visita["hora_inicio"]
        for ruta in rutas_voraz.values()
        for visita in ruta
    )

    total_espera = sum(
        visita["hora_inicio"] - visita["hora_llegada"]
        for ruta in rutas_voraz.values()
        for visita in ruta
    )

    print("\n===== INDICADORES DEL VORAZ =====")

    print(
        f"Pacientes atendidos: {total_atendidos}/{len(pacientes)}"
    )

    print(
        f"Pacientes pendientes: {len(pacientes) - total_atendidos}"
    )

    print(
        f"Tiempo total de traslado: {total_traslado} minutos"
    )

    print(
        f"Tiempo total de espera: {total_espera} minutos"
    )

    print(
        f"Tiempo total de atención: {total_atencion} minutos"
    )

    print(
        f"Tiempo de ejecución: {tiempo_ejecucion_voraz:.8f} segundos"
    )

    print("\n===== DISTRIBUCION POR ENFERMERO =====")

    for enfermero_id, ruta in rutas_voraz.items():

        print(
            f"{enfermero_id}: {len(ruta)} pacientes"
        )

    print("\n===== FIN DEL ALGORITMO VORAZ =====")
