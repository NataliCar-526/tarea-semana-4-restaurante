# Tarea Semana 4 - Sistema de Gestión de Restaurante

**Estudiante:** Natalia Belén Carvajal Díaz

---

## Descripción del sistema

Este proyecto implementa un sistema básico de gestión de restaurante utilizando Programación Orientada a Objetos (POO) en Python. El sistema permite:

- Registrar productos (platos, bebidas, postres) con su nombre, precio y categoria.
- Registrar clientes con su nombre, mesa asignada y pedido realizado.
- Administrar la información del restaurante a través de una clase principal que gestiona los productos y clientes registrados.

El objetivo del proyecto no es crear una aplicación compleja, sino demostrar la comprensión de:
- Organización modular del software.
- Separación de responsabilidades en archivos independientes.
- Uso de importaciones para comunicar módulos.
- Aplicación de los conceptos fundamentales de POO: clases, objetos, atributos y métodos.

---

### Estructura del proyecto

| Archivo | Responsabilidad |
|---------|-----------------|
| modelos/producto.py | Define la clase Producto con atributos: nombre, precio, categoría. |
| modelos/cliente.py | Define la clase Cliente con atributos: nombre, mesa, pedido. |
| servicios/restaurante.py | Define la clase Restaurante que gestiona listas de productos y clientes. |
| main.py | Punto de entrada del programa. Crea objetos, los agrega al restaurante y muestra la información. |

---

## Reflexión sobre la modularización

**¿Por qué es importante modularizar el software?**

Modularizar significa dividir el código en partes independientes (módulos) que se encargan de responsabilidades específicas. Este enfoque ofrece varias ventajas:

### 1. Organización
Cada archivo tiene un propósito claro. Si necesito modificar algo relacionado con los productos, se exactamente que debo ir a producto.py. Esto facilita la navegación y comprensión del proyecto.

### 2. Reutilización
Las clases pueden ser importadas y utilizadas en otros proyectos sin necesidad de copiar todo el código. Por ejemplo, la clase Producto podría ser reutilizada en un sistema de inventario diferente.

### 3. Mantenibilidad
Si hay un error en la gestión de clientes, solo debo revisar cliente.py y restaurante.py. No tengo que buscar en un archivo gigante con todo el código mezclado.

### 4. Trabajo en equipo
Varias personas pueden trabajar en diferentes módulos al mismo tiempo sin causar conflictos. Un programador puede trabajar en producto.py mientras otro trabaja en cliente.py.

### 5. Escalabilidad
El proyecto puede crecer agregando nuevos módulos (ej: pedidos.py, mesas.py, reservas.py) sin romper lo que ya funciona.

### Separación de responsabilidades en este proyecto

- modelos/ → Define la estructura de los datos (qué es un producto, qué es un cliente).
- servicios/ → Define la lógica de negocio (cómo se gestiona el restaurante).
- main.py → Controla la ejecución y demostración del sistema.

Esta separación permite que el código sea mas limpio, comprensible y fácil de mantener a largo plazo.

---