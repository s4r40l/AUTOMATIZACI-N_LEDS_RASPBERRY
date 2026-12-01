# Automatización de LEDs con Raspberry Pi

Este proyecto consiste en un prototipo de domótica desarrollado como proyecto final del Ciclo Formativo de Grado Medio de Sistemas Microinformáticos y Redes (SMR).

La aplicación permite controlar un circuito de LEDs mediante una interfaz web alojada en una Raspberry Pi. Además, incorpora un bot de Telegram que permite consultar el estado de los LEDs de forma remota.

## Características

- Control de 4 LEDs desde una página web.
- 4 pulsadores virtuales que simulan interruptores individuales.
- 2 interruptores adicionales para:
  - Encender todos los LEDs.
  - Apagar todos los LEDs.
- Integración con Telegram mediante un bot.
- Consulta remota del estado de los LEDs desde Telegram.
- Compatible con Raspberry Pi 4B.

## Requisitos

- Raspberry Pi 4B (o modelo compatible).
- Sistema operativo Raspberry Pi OS.
- Conexión a Internet (para el funcionamiento del bot de Telegram).
- Circuito con 4 LEDs y el cableado correspondiente.

## Funcionamiento

Una vez desplegada la aplicación en la Raspberry Pi:

1. El usuario accede a la interfaz web desde cualquier dispositivo conectado a la misma red.
2. Desde la página puede encender o apagar cada LED individualmente.
3. También puede encender o apagar todos los LEDs mediante los controles globales.
4. El bot de Telegram permite consultar en cualquier momento cuáles de los LEDs están encendidos.

## Instalación

1. Clonar el repositorio:

```bash
git clone https://github.com/usuario/repositorio.git
```

2. Acceder al directorio del proyecto:

```bash
cd repositorio
```

3. Configurar las dependencias necesarias.

4. Ejecutar la aplicación en la Raspberry Pi.

## Tecnologías utilizadas

- Raspberry Pi 4B
- HTML
- CSS
- JavaScript
- Telegram Bot API

## Autores

Este proyecto ha sido desarrollado por:

- Sara Oliva
- Biel Viñas
- Joan Roca

## Licencia

Los códigos incluidos en este repositorio han sido desarrollados específicamente para este proyecto académico.
