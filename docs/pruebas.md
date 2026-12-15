[English](testing.md) · **Español**

# Validación de RC9.9.1

[Volver a la guía](../README.es.md) · [Matriz de pruebas en Windows](../tests/pc.csv)

## RC9.9.1 · Laboratorio

Comparamos 450 000 valores de PS con la RC9.8.8 y comprobamos el ancho de EXP en 104 000 casos, incluidas subidas de nivel. Simulamos 1 000 sesiones de 500 fotogramas con cambios de resolución y limpieza entre combates. Las pruebas del instalador se ejecutaron en Node con una página simulada.

Antes de marcar la versión como estable, prueba en Windows una subida de nivel, Surf junto a un aliado, la segunda selección en dobles, el historial con H y la recuperación del archivo original. Comprueba también el modo cooperativo con un compañero que use Classic.

## Tarjetas de movimientos

Se probaron 268 800 combinaciones de tamaños, nombres, PP y efectividad con métodos extraídos y dependencias simuladas. También se verificaron 602 posiciones de paneles y 249 dibujos de categoría. Las pruebas de regresión simularon 19 200 turnos. El instalador se verificó en ambos idiomas con 20 entradas compatibles.

Falta comprobar la nitidez y el rendimiento en el juego en Windows. En individuales y dobles, revisa nombres largos, PP bajos, selección de objetivo y regreso al menú.

## Objetos X en RC9.8.2

Se probaron los métodos extraídos del cliente con 3.440 comprobaciones sobre seis estadísticas, niveles iniciales de −6 a +6, distintos objetivos, respuestas repetidas y correcciones del servidor. También se repitieron las 240 secuencias simuladas de combate. Falta probar la respuesta real de MonMMO en PC.

La interfaz sigue los objetos que usa el jugador local. Si llega una respuesta con el objetivo pero sin una actualización de niveles, se estiman dos niveles. El servidor puede aplicar otras reglas. Una respuesta sin objetivos no genera un aumento. Si el indicador falta o el valor difiere, anota el objeto, el objetivo, el nivel anterior y el mensaje del registro. Comprueba además los objetos que usa el compañero en co-op.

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
