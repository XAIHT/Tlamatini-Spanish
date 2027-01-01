<!-- Tlamatini Author Banner — Angela López Mendoza · @angelahack1 -->

# Muestra a quién está esperando · 31 de diciembre de 2026

Este cambio está en `main`, después de la versión 2.5.1. La próxima compilación lo incluye.

## Una línea mientras un agente trabaja

Un agente puede necesitar muchos minutos. Hasta ahora el chat se quedaba en silencio mientras Tlamatini esperaba, y una espera larga parecía un bloqueo. Ahora aparece una línea al final del chat cada 30 segundos, más o menos:

- `Executer sigue trabajando. Lleva 1 minuto.`
- `Image-Interpreter sigue trabajando: imagen 1 de 2. Lleva 2 minutos.`, cuando el registro del agente dice por dónde va.
- `Executer lleva 1 minuto en silencio. Sigo esperando.`, cuando el agente no ha dado señales de vida durante al menos un minuto.

La línea no es un mensaje. Nunca se guarda en el historial del chat, el modelo no la lee y desaparece cuando termina la espera. Cancelar y los mensajes nuevos funcionan como antes. El mismo texto se escribe en `tlamatini.log`, con el prefijo `[RUN-WAIT]`.

Los límites no cambiaron: tres minutos sin señales de vida y treinta minutos en total para un agente en una misma petición.

## El registro pone cada línea en su mensaje

Con varios mensajes en un chat, las líneas `[CONTEXT]` de `tlamatini.log` conservaban la etiqueta del primer mensaje, como `[a1]`. Ahora llevan la etiqueta del mensaje al que pertenecen.

## Comprobaciones

- Un chat real en cada edición, con un modelo local y una ventana visible de Chrome: la primera línea llegó a los 30 segundos y las siguientes cada 30 a 37 segundos. El chat y el registro mostraron las mismas líneas, y la línea desapareció después de la respuesta.
- 111 pruebas unitarias en cada edición.
- La línea `image 1 of 2` se vio en pantalla en la edición en inglés. Esa ejecución se detuvo antes de la segunda imagen.
