<!-- Tlamatini Author Banner — Angela López Mendoza · @angelahack1 -->
# Firmware con Tlamatini 2.2.0

[Notas de la versión](changes/2026-12-14-v2.2.0.md) · [Catálogo](agent-coverage.md)

## De la placa al primer mensaje

1. Lee el modelo de la placa y del microcontrolador. En el chat puedes pedir «Crea un proyecto para nucleo_f411re con Arduino, compílalo y detente antes de grabar». En un flujo coloca un agente por acción. Usa la misma ruta en cada paso.
2. Ejecuta `validate` para revisar el entorno. Selecciona una fila de la tabla, crea el proyecto y compila sin conectar la placa. La primera compilación puede descargar herramientas. Guarda el registro y comprueba el archivo de firmware.
3. Para grabar por USB, identifica la placa con `device_list` o el programa del fabricante. Define `port` antes de subir. Con varios puertos, una placa distinta o un puerto ausente, corrige la selección antes de volver a intentar. En STM32 el puerto serie sirve para leer mensajes. El programador SWD se comprueba por separado.
4. Incluye un identificador único de compilación que se imprima periódicamente. Configura `expected_output` con ese texto literal y usa `monitor_session` o la operación combinada del agente. Después del reinicio comprueba otra vez con `monitor` o `logs`. Un mensaje genérico también podría venir del firmware anterior.

## Ajustes de ejemplo

| Agente | Placa y entorno | Acciones sin grabación |
|---|---|---|
| Arduiner | `fqbn=arduino:avr:uno`, `core_version=1.8.8` | `sketch_path` → `create_project` → `build` |
| ESP32er | `board=esp32dev`, `framework=arduino` | `project_dir` → `create_project` → `build` |
| ESP32er | `esp32-s3-devkitc-1`, `esp32-c6-devkitc-1` · `framework=espidf` | `create_project` → `build` |
| ESP32er | `d1_mini` · `espressif8266@4.2.1` · `arduino` | `create_project` → `build` |
| STM32er | `stm32_backend=platformio` · `nucleo_f411re`, `nucleo_h563zi` · `arduino` | `create_project` → `build` |
| STM32er | `nucleo_c031c6` · `arduino` / `stm32cube` | `create_project` → `build` |
| ESPHomer | `platform=esp32` · `board=esp32-c6-devkitc-1` · `framework=esp-idf` | `config_path` → `new_config` → `config` → `compile` |

## Compatibilidad y configuración

- **PlatformIO**. El perfil `current` separa Core 6.2.0 de instalaciones anteriores. Los proyectos nuevos fijan la plataforma de la placa. ESP32 usa espressif32 9.0.0 o 7.0.1 con `platform_profile=legacy`. Usa `configured` para herramientas administradas por ti. STM32 usa ststm32 20.1.0. Conserva el archivo platformio.ini de un proyecto anterior. Define `environment` si hay varios entornos sin un único predeterminado. Usa `pkg_list` y guarda las versiones de bibliotecas y compilador con el proyecto.
- **STM32**. El modelo de chip por sí solo no determina el mapa de una placa. H563ZI admite Arduino en el catálogo incluido. Para STM32Cube elige una placa que lo declare. El ejemplo HAL no imprime por serie. Para grabar por PlatformIO se necesita `upload_protocol = stlink` y una única sonda confirmada por STM32CubeProgrammer. Comprueba físicamente la conexión al microcontrolador. La plantilla MCP es específica de STM32F407VG.
- **Arduino**. La herramienta administrada es Arduino CLI 1.6.0. El ejemplo AVR corresponde a Uno clásico. Selecciona el FQBN y el núcleo correctos para otras placas. Fija las versiones de las bibliotecas con `lib_spec` y conserva las opciones de placa y programador. No sustituyas un núcleo que necesita otro proyecto.
- **ESPHome 2026.11.3**. Conserva `use_secrets=true`. Edita localmente secrets.yaml para completar el Wi-Fi. Usa una clave aleatoria de 32 bytes en base64 por dispositivo para el cifrado de la API y OTA. Guarda el archivo en privado. Si faltan claves en uno existente, completa los nombres solicitados o elige otra carpeta. Para C2, C5, C6, C61, H2 y P4 usa esp-idf. Verifica que la placa tenga Wi-Fi y que el GPIO corresponda a tu LED. La carga inicial por USB precede a la actualización OTA por dirección explícita.

En proyectos ESP-IDF, ESP32er aísla la compilación de la configuración de CMake y vcpkg del equipo. Si el proyecto conserva la caché de otro compilador, selecciona un directorio de compilación limpio. Las plantillas ESP-IDF compilan el programa, el entorno de PlatformIO y sus dependencias para acortar el comando de enlace de Windows. Declara los componentes adicionales en `REQUIRES` de `src/CMakeLists.txt`.

En Windows elige una ruta corta para `pio_core_dir` si el compilador Xtensa antiguo informa `CreateProcess`. Las rutas de inclusión largas pueden agotar la línea de comandos.

ESP32er y STM32er con PlatformIO leen el puerto directamente con pySerial. Elige el puerto USB aunque Windows también muestre puertos Bluetooth. Ajusta `baud` a la velocidad del firmware. El monitor espera hasta `monitor_seconds`, termina antes si encuentra `expected_output` y libera el puerto. El monitor por sí solo no carga firmware.

## Decisiones del flujo

Revisa los tres campos antes de continuar. `build_status` indica compilación, `upload_status` indica transferencia y `verification_status` indica lectura del dispositivo. `succeeded` confirma la operación solicitada. `observed` indica texto sin una coincidencia exigida. `skipped` significa que se omitió una operación y `unrequested` que no se pidió. Si la carga tuvo éxito y la verificación marcó `failed`, revisa el puerto, la velocidad y `monitor_seconds` antes de leer otra vez. Evita repetir automáticamente la grabación. Un cambio de puerto sólo se sigue con un número de serie USB único.

Las acciones `scaffold_build_upload`, `scaffold_build_flash` y `scaffold_compile_upload` incluyen una escritura cuando hay un destino válido. Para compilar únicamente, usa las acciones de la tabla. El catálogo indica compatibilidad declarada. La prueba física sigue siendo necesaria.

La acción test de PlatformIO puede grabar la placa. Confirma el puerto de prueba y, para STM32, la sonda. La suite local siguiente utiliza dispositivos simulados.

## Referencias y pruebas

[PlatformIO ESP32](https://github.com/platformio/platform-espressif32/releases/tag/v9.0.0) · [STM32](https://github.com/platformio/platform-ststm32/releases/tag/v20.1.0) · [Arduino CLI](https://github.com/arduino/arduino-cli/releases/tag/v1.6.0) · [ESPHome](https://esphome.io/components/esp32/) · [OTA](https://esphome.io/components/ota/esphome/)

Pruebas aisladas en una consola visible — `python scripts/check_firmware_projects.py`.
