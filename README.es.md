[English](README.md) · **Español**

<div align="center">
  <img src="docs/media/brand.svg" width="820" alt="Igfer Battle UI para MonMMO">
  <p><strong>Windows PC · MonMMO 0.2.223 · RC9.9.1</strong></p>
  <p><a href="#la-rc991-en-combate">Prototipos</a> · <a href="#instalación">Instalación</a> · <a href="#en-combate">Funciones</a> · <a href="docs/soporte.md">Solución de problemas</a> · <a href="docs/pruebas.md">Pruebas</a> · <a href="CHANGELOG.es.md">Cambios</a></p>
</div>

# Elige tu movimiento con el campo a la vista

¿Surf también alcanzará a tu compañero? ¿Cuánto recuperó el rival en el último turno? **Igfer Battle UI** reúne los objetivos, los cambios de estadísticas y el historial junto a tus movimientos. En dobles y cooperativo puedes seguir a los cuatro Pokémon sin perder de vista a quién le toca actuar.

**[Descargar para Windows · ZIP](https://github.com/Igfer77/igfer-battle-ui/archive/refs/heads/main.zip)** · [Ayuda](docs/soporte.md) · [Reportar un problema](https://github.com/Igfer77/igfer-battle-ui/issues/new/choose)

> Versión candidata para [MonMMO](https://monmmo.com/download) **0.2.223**. Si tu cliente ya cambió de versión, conserva la actualización oficial.

## La RC9.9.1 en combate

*Prototipos con los iconos de la versión actual y datos de ejemplo. Omitimos el escenario y los personajes para que puedas leer los paneles.*

**Individuales · ¿Cuántos PS perdiste realmente?** Blastoise recibe 36 PS de daño y recupera 9 con Restos. El registro separa ambos efectos y muestra el porcentaje de cada uno.

![Prototipo de individuales con PS, lluvia y registro de daño y curación](docs/media/singles-991.png)

**Movimientos · Compara antes de elegir.** Contra Arcanine, Surf hace daño supereficaz y conserva 13 de 15 PP. A la derecha puedes consultar potencia, precisión y categoría.

![Prototipo del menú Fight con Surf seleccionado y sus detalles](docs/media/moves-991.png)

**Dobles y cooperativo · ¿Vale la pena usar Surf?** Rhydon es vulnerable al agua (×4) y Gyarados la resiste (×0.5). El marco rojo avisa que tu propio Arcanine también está en el área (×2).

![Prototipo de dobles con dos rivales en cian y el aviso Ally in range sobre Arcanine](docs/media/doubles-991.png)

## Instalación

1. **Extrae el ZIP** y abre la carpeta `download`. Cierra MonMMO y su launcher.
2. Pulsa **Win + R**, pega `%LOCALAPPDATA%\MonMMO\game\MonMMO\app` y pulsa Enter. **Copia** `client-0.2.223.jar` a otra carpeta como respaldo. Deja abierta la carpeta `app`.
3. Abre **Igfer-RC9.9.1.html** en Chrome o Edge. Pulsa **Elegir mi JAR**, selecciona el archivo de `app` y pulsa **Descargar JAR verificado**. El navegador procesa el archivo en tu PC.
4. Copia el JAR descargado a `app` y confirma el reemplazo. Debe llamarse exactamente `client-0.2.223.jar`. Quita cualquier sufijo como `(1)` antes de copiarlo.
5. Abre el juego y elige **Settings → Display → Battle → Igfer Battle UI**. Entra en un combate nuevo y mantén **H** para ver el historial.

¿Ya usas Igfer? Sigue los mismos pasos y conserva tu respaldo original. Si el instalador no reconoce el archivo, [revisa la versión](docs/soporte.md).

## Qué cambia en la RC9.9.1

- **Antes de atacar**, el marco amarillo indica tu objetivo y el cian muestra las alternativas. En ataques de área compatibles, el rojo avisa si tu aliado está dentro del alcance previsto.
- **Durante el turno**, identifica el clima, el terreno y las barreras por sus iconos. Pasa el cursor sobre cada ficha para consultar detalles.
- **Después del turno**, revisa el daño y la curación con **H**. Las barras de PS y EXP recuperan la animación de la RC9.8.8.

![Guía de iconos de clima, terreno, trampas, barreras y otros efectos](docs/media/field-hd.png)

La previsión reconoce 31 ataques de área por su nombre en inglés. La efectividad se estima con los tipos visibles. Las habilidades y otros efectos pueden cambiar el resultado. Los movimientos observados dependen de los mensajes en inglés del combate.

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

Proyecto comunitario de **Igfer77**. Sin afiliación oficial con MonMMO. Esta distribución para PC no incluye ROM, credenciales ni el cliente completo. Android queda fuera de esta versión.
