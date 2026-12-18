[English](README.md) · **Español**

<div align="center">
  <img src="docs/media/brand.svg" width="820" alt="Igfer Battle UI para MonMMO">
</div>

## [Descargar client-0.2.224.jar](https://raw.githubusercontent.com/Igfer77/igfer-battle-ui/586766086f3779e5f1a4eeb364cd089bd83ed5d5/client-0.2.224.jar)

**Windows · Igfer Battle UI 1.0 RC1 · 17.73 MB**

Solo para **MonMMO 0.2.224**. Si en tu carpeta aparece otra versión, conserva el cliente oficial.

### Instalación

1. Cierra MonMMO y el launcher. Pulsa **Win + R**, pega `%LOCALAPPDATA%\MonMMO\game\MonMMO\app` y pulsa Enter.
2. Guarda una copia del original fuera de `app`. Reemplaza `client-0.2.224.jar` con el archivo descargado. Conserva el nombre exacto, sin `(1)`.
3. Abre el juego. En **Settings → Display → Battle**, usa las flechas para elegir **Igfer Battle UI**. Entra en un combate y mantén **H** para ver el historial.

[Ayuda](docs/soporte.md) · [SHA-256](SHA256SUMS.txt) · [Pruebas](docs/pruebas.md) · [Cambios](CHANGELOG.es.md)

¿Surf también alcanzará a tu compañero? ¿Cuánto recuperó el rival en el último turno? **Igfer Battle UI** reúne los objetivos, los cambios de estadísticas y el historial junto a tus movimientos. En dobles y cooperativo puedes seguir a los cuatro Pokémon sin perder de vista a quién le toca actuar.

En dobles, el borde dorado identifica al Pokémon que elige acción. Mantén **H** para revisar el daño y la recuperación de cada equipo por turno. Cuando se acumulan cambios de estadísticas, el panel prioriza los más importantes y conserva el detalle al pasar el cursor.

## Vista previa del combate

*Prototipos con los iconos de la versión actual y datos de ejemplo. Omitimos el escenario y los personajes para que puedas leer los paneles.*

**Individuales · ¿Cuántos PS perdiste realmente?** Blastoise recibe 36 PS de daño y recupera 9 con Restos. El registro separa ambos efectos y muestra el porcentaje de cada uno.

![Prototipo de individuales con PS, lluvia y registro de daño y curación](docs/media/singles-991.png)

**Movimientos · Compara antes de elegir.** Contra Arcanine, Surf hace daño supereficaz y conserva 13 de 15 PP. A la derecha puedes consultar potencia, precisión y categoría.

![Prototipo del menú Fight con Surf seleccionado y sus detalles](docs/media/moves-991.png)

**Dobles y cooperativo · ¿Vale la pena usar Surf?** Rhydon es vulnerable al agua (×4) y Gyarados la resiste (×0.5). El marco rojo avisa que tu propio Arcanine también está en el área (×2).

![Prototipo de dobles con dos rivales en cian y el aviso Ally in range sobre Arcanine](docs/media/doubles-991.png)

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

### Cómo leer el historial

Mantén **H**, usa **PgUp / PgDn** para cambiar de página y suelta **H** para regresar. Una pérdida de 36 PS sobre 144 aparece como `−36 HP · 25%`. Si el servidor normaliza los PS del rival, los números reflejan esa escala y no permiten deducir los PS ocultos.

### Volver a la interfaz anterior

Para cambiar de estilo, elige **Classic** o **TestMMO** y abre otro combate. Para desinstalar la modificación, cierra el juego y el launcher y restaura la copia original de la misma versión. [Ayuda para comprobar el archivo instalado](docs/soporte.md).

---

Mod comunitario de **Igfer77** para PC. La descarga contiene el cliente modificado. Sin afiliación oficial con MonMMO.
