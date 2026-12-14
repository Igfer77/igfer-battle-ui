[English](testing.md) · **Español**

# Validación de RC9.8.1

[Volver a la guía](../README.es.md) · [Matriz de pruebas en Windows](../tests/pc.csv)

## Resultados de laboratorio

Se ejecutaron componentes del cliente en Java 21 con dependencias simuladas y versiones de clase adaptadas en memoria. El paquete conserva su formato original.

| Comprobación | Resultado |
| --- | --- |
| 120 secuencias individuales y 120 dobles de 80 turnos | 19.200 turnos simulados sin fallos detectados |
| Eventos de PS | 36.819 pérdidas y 16.108 curaciones contrastadas |
| Selección de objetivos | 28.800 selecciones hasta el envío simulado |
| Estadísticas | 273 comprobaciones, 1.524 combinaciones en dobles y 5.000 conjuntos mixtos |
| Interfaz horizontal | 576 distribuciones con 2.304 tarjetas y 4.032 posiciones de Poké Balls |
| Indicadores shiny y normales | 1.152 comprobaciones de dibujo con y sin género |
| Historial | Paginación y rotación de entradas en un registro de 3.500 turnos |

## Pruebas pendientes en equipos reales

Usa una copia del CSV por equipo. Anota en cada fila el resultado, resolución y observaciones. Prueba el mismo escenario con Classic cuando sea posible. En co-op registra qué interfaz utiliza cada jugador y quién lidera el grupo.

Antes de marcar la versión como estable, revisa los resultados con el cliente en línea. Prioriza bloqueos, acciones enviadas al objetivo incorrecto, pérdida del turno del segundo aliado y fallos al restaurar el cliente. Las simulaciones no miden FPS, conexión al servidor ni la apariencia final en cada GPU.

## Verificación local del JAR generado

Con Python 3, desde la raíz del repositorio, indica la ruta del archivo que produjo el instalador.

```powershell
py tests/verificar.py "C:\ruta\client-0.2.223.jar"
```

La prueba lee el archivo sin ejecutarlo. Comprueba su huella, integridad y componentes principales.
