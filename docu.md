# DOCUMENTACIÓN


## Cómo subir el código en el flash

1. Activar el .venv `source .venv/bin/activate`
2. Hacer los cambios en el código.
3. `esptool.py --chip esp32 --port /dev/ttyUSB0 --baud 460800 erase_flash && esptool.py --chip esp32 --port /dev/ttyUSB0 --baud 460800 write_flash -z 0x1000 ESP32_GENERIC*.bin `
