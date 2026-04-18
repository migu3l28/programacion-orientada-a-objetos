# Proyecto POO en Python

Este proyecto es una pequeña demostración de Programación Orientada a Objetos (POO) en Python. Está diseñado para ilustrar conceptos como clases, herencia, métodos, atributos y sobrescritura de métodos.

---

## Estructura del proyecto

- `main.py`: archivo principal que ejecuta una demostración de las clases definidas.
- `seres_vivos/ser_vivo.py`: clase base `SerVivo` con atributos y métodos comunes a cualquier ser vivo.
- `mamiferos/mamifero.py`: clase `Mamifero` que hereda de `SerVivo` y agrega atributos y comportamiento específicos de los mamíferos.
- `personas/persona.py`: clase `Persona` que hereda de `Mamifero`, representando a una persona como un mamífero con comportamientos adicionales.

---

## Clases principales

### `SerVivo`

Clase base que representa un ser vivo genérico.

Atributos:
- `nombre`
- `edad`
- `especie`
- `habitat`
- `vivo`

Métodos:
- `alimentarse()`
- `respirar()`
- `mostrar_info()`

### `Mamifero`

Hereda de `SerVivo` y modela un mamífero.

Atributos adicionales:
- `pelaje`
- `gestacion_meses`
- `amamantar`

Métodos adicionales:
- `alimentarse()` (comportamiento especializado según si está amamantando o no)
- `dar_a_luz()`
- `mostrar_info()` (sobrescribe para mostrar datos de mamífero)

### `Persona`

Hereda de `Mamifero` y representa una persona con comportamientos humanos.

Atributos adicionales:
- `idioma`
- `ocupacion`

Métodos adicionales:
- `alimentarse()`
- `comunicarse()`
- `trabajar()`
- `mostrar_info()` (sobrescribe para mostrar datos de persona)

---

## Cómo ejecutar

1. Asegúrate de tener Python instalado (recomendado Python 3.8+).
2. Abre una terminal en la carpeta del proyecto `poo_python`.
3. Ejecuta:

```bash
python main.py
```

Verás una demostración de objetos creados y sus comportamientos.

---

## Ejemplo de salida

- Información de un `SerVivo`.
- Información y comportamiento de un `Mamifero`.
- Información y comportamiento de una `Persona`.

---

## Qué se demuestra en este proyecto

- Definición de clases en Python.
- Uso de constructores (`__init__`).
- Encapsulamiento básico de atributos.
- Herencia simple y múltiple jerárquica (`SerVivo -> Mamifero -> Persona`).
- Sobrescritura de métodos.
- Llamada a métodos de la clase padre con `super()`.

---

## Notas

- El proyecto está pensado como ejemplo educativo para entender la relación entre clases y objetos.
- Se puede extender agregando más tipos de seres vivos, animales y comportamientos.
