def calcular_metricas(
    deteccion_min: int,
    analisis_min: int,
    implementacion_min: int,
    pruebas_min: int,
) -> dict:
    # MTTR: tiempo desde que se inicia la atención/detección hasta restaurar el servicio
    mttr_min = deteccion_min + analisis_min + implementacion_min + pruebas_min
    # Lead Time: tiempo total del ciclo incluyendo gestión/cola y despliegue final (+15 min de margen operativo)
    lead_time_min = mttr_min + 15

    return {
        "deteccion_min": deteccion_min,
        "analisis_min": analisis_min,
        "implementacion_min": implementacion_min,
        "pruebas_min": pruebas_min,
        "mttr_min": mttr_min,
        "lead_time_min": lead_time_min,
    }


def formatear_horas_minutos(minutos: int) -> str:
    horas = minutos // 60
    resto = minutos % 60
    return f"{horas}h {resto:02d}min ({minutos} min)"


if __name__ == "__main__":
    metricas = calcular_metricas(
        deteccion_min=15,
        analisis_min=40,
        implementacion_min=35,
        pruebas_min=35,
    )
    print("\n=== MÉTRICAS DE RESOLUCIÓN — INCIDENCIA #204 ===")
    print(f"Detección:      {metricas['deteccion_min']} min")
    print(f"Análisis:       {metricas['analisis_min']} min")
    print(f"Implementación: {metricas['implementacion_min']} min")
    print(f"Pruebas:        {metricas['pruebas_min']} min")
    print("-" * 46)
    print(f"MTTR:           {formatear_horas_minutos(metricas['mttr_min'])}")
    print(f"Lead Time:      {formatear_horas_minutos(metricas['lead_time_min'])}")