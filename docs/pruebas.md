[English](testing.md) · **Español**

# Validación en Windows

[Volver a la guía](../README.es.md) · [Matriz de pruebas en Windows](../tests/pc.csv)

## Windows · MonMMO 0.2.226

Se verificaron la suma SHA-256, la integridad del JAR y los componentes de combate, equipo y subida de nivel. Estas comprobaciones no ejecutan el juego.

## 1.0 RC1 · Windows · MonMMO 0.2.224

Las simulaciones cubrieron 500.000 fotogramas, 50.000 combinaciones de estadísticas y 3.500 turnos de historial. Se verificó el selector de interfaz. Queda por validar el renderizado en Windows y los combates en línea, incluidos dobles y cooperativo.

## RC9.9.2 · MonMMO 0.2.223

La interfaz reutiliza las medidas del texto y los nombres de Pokémon shiny. También conserva datos de varios Pokémon cuando sus identificadores coinciden en la caché. Las animaciones de PS y EXP se mantienen.

Se simularon 19.200 turnos, 500.000 fotogramas en 1.000 sesiones y 268.800 configuraciones de movimientos. Se contrastaron 450.000 valores de PS y 104.000 casos de EXP. En una prueba específica con cuatro nombres shiny, cuatro anchos y cuatro identificadores en conflicto, la mediana de memoria asignada por ciclo pasó de 1.904 a menos de 1 byte. La prueba general mantuvo 15,28 bytes por fotograma simulado. Estas cifras no miden los FPS del juego.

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

## Verificación local del JAR descargado

Con Python 3, desde la raíz del repositorio, indica la ruta del JAR descargado.

```powershell
py tests/verificar.py "C:\ruta\client-0.2.226.jar"
```

La prueba lee el archivo sin ejecutarlo. Comprueba su huella, integridad y componentes principales.
