# Introducción a Clases y Objetos en Python

> Material de introducción para el repositorio [KuroGxbo/Clases](https://github.com/KuroGxbo/Clases)

---

## ¿Qué es una Clase?

Una **clase** es como un molde o plantilla que define las características y comportamientos que tendrán los objetos que se creen a partir de ella.

Piénsalo así:

- La clase `Carro` describe **qué es** un carro (tiene marca, motor, color…)
- Un **objeto** es un carro específico: el Volkswagen Blanco con motor Inline Six que creamos en el código

```
Clase  ──►  Molde / Plano
Objeto ──►  Producto fabricado con ese molde
```

---

## ¿Qué es un Objeto?

Un **objeto** es una instancia de una clase. Es decir, es la "cosa real" creada a partir del molde.

En este repositorio creamos dos objetos:

```python
carro = Carro()
amor  = Cookie()
```

Cada uno de ellos es independiente y tiene sus propios datos.

---

## Estructura de una Clase en Python

```python
class NombreDeLaClase:

    def __init__(self):
        # Atributos (características del objeto)
        self.atributo = None

    def metodo(self):
        # Comportamiento del objeto
        pass
```

| Concepto | Descripción |
|---|---|
| `class` | Palabra clave para definir una clase |
| `__init__` | Constructor: se ejecuta al crear el objeto |
| `self` | Referencia al propio objeto |
| **Atributo** | Variable que guarda información del objeto |
| **Método** | Función que define el comportamiento del objeto |

---

## Ejemplo 1 — Clase `Carro`

Esta clase vive en `Clases/Padre/Carro.py` y representa un automóvil con sus características.

```python
from Clases.Padre.Carro import Carro

carro = Carro()
carro.CrearCarro("Volkswagen", "Inline Six", "Blanco", False, 3.5)

print(f"Mi Carro: {carro.marca}")
```

### ¿Qué está pasando aquí?

1. `Carro()` → se crea un objeto vacío usando la clase `Carro`
2. `.CrearCarro(...)` → se llama al **método** que inicializa sus datos:
   - `"Volkswagen"` → marca
   - `"Inline Six"` → tipo de motor
   - `"Blanco"` → color
   - `False` → ¿es eléctrico? No
   - `3.5` → cilindrada en litros
3. `carro.marca` → accedemos al **atributo** `marca` del objeto

---

## Ejemplo 2 — Clase `Cookie`

Esta clase vive en `PooClases/Galleta/Cookie.py` y representa una galleta con sus propiedades.

```python
from PooClases.Galleta.Cookie import Cookie

amor = Cookie()
amor.CrearGalleta(False, True, "Naranja", 0.2, 1)

print(f"Mi galleta es: {amor.Sabor}")

amor.ComerGalleta("Amor Naranja", True)
```

### ¿Qué está pasando aquí?

1. `Cookie()` → se crea un objeto galleta
2. `.CrearGalleta(...)` → método que define las propiedades:
   - `False` → ¿tiene chocolate? No
   - `True` → ¿tiene relleno? Sí
   - `"Naranja"` → sabor
   - `0.2` → tamaño (kg)
   - `1` → cantidad
3. `amor.Sabor` → accedemos al **atributo** `Sabor`
4. `.ComerGalleta("Amor Naranja", True)` → llamamos a otro **método** del objeto

---

## Estructura del Repositorio

```
Clases/
│
├── main.py                    # Punto de entrada: crea y usa los objetos
│
├── Clases/
│   └── Padre/
│       └── Carro.py           # Definición de la clase Carro
│
└── PooClases/
    └── Galleta/
        └── Cookie.py          # Definición de la clase Cookie
```

> 💡 Separar cada clase en su propio archivo es una **buena práctica** que mantiene el código organizado y fácil de mantener.

---

## Conceptos Clave — Resumen

| Término | Significado | Ejemplo en el repo |
|---|---|---|
| **Clase** | Plantilla / molde | `Carro`, `Cookie` |
| **Objeto** | Instancia de una clase | `carro`, `amor` |
| **Atributo** | Dato del objeto | `carro.marca`, `amor.Sabor` |
| **Método** | Acción del objeto | `CrearCarro()`, `ComerGalleta()` |
| **Instanciar** | Crear un objeto desde una clase | `carro = Carro()` |

---

## ¿Por qué usar Clases?

- ✅ **Organización**: el código queda agrupado por responsabilidades
- ✅ **Reutilización**: puedes crear muchos objetos del mismo tipo
- ✅ **Claridad**: el código se lee casi como lenguaje natural
- ✅ **Escalabilidad**: fácil de ampliar y modificar

```python
# Puedo crear muchos carros diferentes con la misma clase
carro1 = Carro()
carro1.CrearCarro("Toyota", "V6", "Rojo", False, 2.0)

carro2 = Carro()
carro2.CrearCarro("Tesla", "Eléctrico", "Negro", True, 0.0)
```

---
