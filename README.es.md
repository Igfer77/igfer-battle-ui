[English](README.md) · **Español**

<div align="center">
  <img src="docs/media/brand.svg" width="820" alt="Igfer Battle UI para MonMMO">
  <p><strong>Windows PC · MonMMO 0.2.223 · RC9.8.8-test</strong></p>
  <p><a href="#instalación">Instalación</a> · <a href="#en-combate">Funciones</a> · <a href="docs/soporte.md">Solución de problemas</a> · <a href="docs/pruebas.md">Pruebas</a> · <a href="CHANGELOG.es.md">Cambios</a></p>
</div>

Igfer Battle UI reúne las acciones, los PS y el historial de cada turno en la pantalla de combate de MonMMO. Puedes usarla en individuales, dobles y co-op, y volver a la interfaz original desde **Settings → Display → Battle**.

**RC9.8.8-test** · El menú Fight mantiene la cuadrícula 2 × 2. Cada tarjeta muestra el tipo a la izquierda, el multiplicador de efectividad y los PP. El amarillo indica la selección.

![Combate individual con Iron Thorns y Ponyta, menú de acciones a la izquierda y registro a la derecha](docs/media/singles.png)

> **Antes de instalar**  
> Esta versión candidata es para pruebas en PC. Comprueba que tu cliente sea **0.2.223**. Si el launcher ya instaló otra versión, conserva el cliente actualizado y espera un parche compatible.

## Instalación

1. Abre [Igfer-RC9.8.8-test.html](download/Igfer-RC9.8.8-test.html) y pulsa **Download raw file** en GitHub. Si descargaste el ZIP del repositorio, extráelo y abre el archivo de la carpeta `download`.
2. Cierra el juego y el launcher. Pulsa **Win + R** y abre la carpeta de instalación habitual.

   ```text
   %LOCALAPPDATA%\MonMMO\game\MonMMO\app
   ```

3. Guarda una copia de `client-0.2.223.jar` fuera de la carpeta del juego. Conserva el original para poder restaurarlo.
4. Abre el HTML descargado en Chrome o Edge actualizado. Si aparece en inglés, pulsa **Español**. Pulsa **Elegir mi JAR** y selecciona el archivo de tu PC. El parche trabaja localmente y comprueba la versión y el resultado con SHA-256.
5. Pulsa **Descargar JAR verificado**. Copia el resultado en `app` y confirma el reemplazo. El nombre debe ser exactamente `client-0.2.223.jar`, sin sufijos como `(1)`.
6. Abre MonMMO, selecciona **Settings → Display → Battle → Igfer Battle UI** y entra en un combate nuevo. Mantén **H** para comprobar que aparece el historial.

El parche reconoce 17 archivos verificados, entre ellos el cliente original, RC9.8.2 y las versiones de prueba hasta RC9.8.7. Cada jugador necesita su propia [instalación de MonMMO](https://monmmo.com/download).

## En combate

| Función | Qué verás |
| --- | --- |
| Individuales | PS animados, porcentaje, experiencia, nivel, género, estado, tipos y estrella dorada de los shiny. |
| Dobles y co-op | Tarjetas por puesto en horizontal. Aliados abajo a la izquierda, rivales arriba a la derecha y Poké Balls en columnas exteriores. |
| Fight | Tipo, categoría, potencia, precisión, prioridad, PP, efectividad y descripción del movimiento. |
| Objetivos | Elige un rival o un aliado cuando el movimiento lo permita. El cliente gestiona los turnos de cada jugador. |
| Mega Evolución | Icono en la descripción del movimiento. Se activa si el juego permite la evolución y el Pokémon lleva la piedra compatible. |
| Objetos X | Si se informa un efecto en tu objetivo sin una actualización de niveles, el panel estima +2 niveles. [Notas de prueba](docs/pruebas.md) |
| Estadísticas | Aumentos en verde y reducciones en rojo. En dobles con muchos cambios se muestran las etapas compactas. |
| Campo y habilidades | Indicadores de efectos, avisos con sprite y detalles al pasar el cursor. |
| Battle Log | Acciones por turno, daño y recuperación en números y porcentajes según la información que comunica el cliente. |

![Vista previa de las tarjetas de movimientos](docs/media/moves-hd.png)

*Vista previa del diseño. El tamaño del texto depende de la ventana. La captura de combate superior corresponde a una versión anterior.*

### Cómo leer el historial

Mantén **H**, usa **PgUp / PgDn** para cambiar de página y suelta **H** para regresar. Una pérdida de 36 PS sobre 144 aparece como `−36 HP · 25%`. Si el servidor normaliza los PS del rival, los números reflejan esa escala y no permiten deducir los PS ocultos.

### Volver a la interfaz anterior

Para cambiar de estilo, elige **Classic** o **TestMMO** y abre otro combate. Para desinstalar la modificación, cierra el juego y el launcher y restaura la copia original de la misma versión. [Ayuda para comprobar el archivo instalado](docs/soporte.md).

---

Proyecto comunitario de **Igfer77**. Sin afiliación oficial con MonMMO. Esta distribución para PC no incluye ROM, credenciales ni el cliente completo. Android queda fuera de esta versión.
