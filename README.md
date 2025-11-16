# 🎯 Búsqueda en Profundidad Pura (BPP)

Implementación del algoritmo de búsqueda en profundidad pura (Pure Depth-First Search) en Python con visualización animada usando Matplotlib.

## 📋 Descripción

Este proyecto implementa el algoritmo de búsqueda en profundidad pura (BPP) para encontrar un camino desde un punto de inicio hasta un objetivo, evitando obstáculos de diferentes formas (triángulo, trapecio y hexágono) en un espacio 2D. Utiliza una estrategia de búsqueda en profundidad con ordenamiento heurístico.

## ✨ Características

- ✅ Implementación completa del algoritmo de búsqueda en profundidad pura (BPP)
- ✅ Uso de heurística (distancia Manhattan) para guiar la búsqueda
- ✅ Detección de colisiones con obstáculos de diferentes formas geométricas
- ✅ Visualización animada del proceso de búsqueda
- ✅ Código completamente comentado en español
- ✅ Soporte para múltiples tipos de obstáculos (triángulo, trapecio, hexágono)

## 🔧 Tecnologías Utilizadas

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge&logo=matplotlib&logoColor=white)

---

## 📦 Requisitos

- 🐍 Python 3.x
- 📊 numpy
- 📈 matplotlib

## 🚀 Instalación

1. Clona el repositorio:
```bash
git clone https://github.com/LuisMatla/bpp.git
cd bpp
```

2. Instala las dependencias:
```bash
pip install numpy matplotlib
```

## 💻 Uso

Ejecuta el script:
```bash
python bpp.py
```

El programa mostrará una animación que visualiza:
- 🟡 **Punto de inicio** (amarillo)
- 🟢 **Punto objetivo** (verde)
- 🔵 **Nodos por visitar** (azul)
- 🔴 **Nodos visitados** (rojo)
- 🟣 **Obstáculos** (triángulo rosa, trapecio naranja, hexágono marrón)

## 🔬 Algoritmo BPP (Búsqueda en Profundidad Pura)

El algoritmo de búsqueda en profundidad pura (BPP) combina:
- **Estrategia LIFO**: Utiliza una pila (stack) para gestionar los nodos
- **Heurística**: Ordena los nodos hijos según su distancia Manhattan al objetivo antes de agregarlos a la pila
- **Búsqueda guiada**: La heurística ayuda a dirigir la búsqueda hacia el objetivo

### Características principales

- Explora en profundidad primero (DFS)
- Utiliza heurística para priorizar nodos más prometedores
- Más eficiente que DFS puro al estar guiado por la heurística
- No garantiza el camino más corto, pero tiende a encontrarlo más rápido

### Diferencia con otros algoritmos

- **BPA (DFS)**: Búsqueda en profundidad sin guía heurística
- **BPP**: Búsqueda en profundidad con ordenamiento heurístico
- **A***: Búsqueda que combina coste real y heurística, garantiza optimalidad

## 🏗️ Estructura del Código

- `Obstaculo_triangulo`: Clase para detectar colisiones con triángulos
- `Obstaculo_hexagono`: Clase para detectar colisiones con hexágonos
- `Obstaculo_trapecio`: Clase para detectar colisiones con trapecios
- `Nodo`: Clase que representa un nodo en el espacio de búsqueda
  - Cálculo de heurística (distancia Manhattan)
  - Generación de nodos hijos
  - Comparación basada en heurística
- `bpp()`: Función principal que implementa el algoritmo de búsqueda en profundidad pura

## 📊 Visualización

La animación muestra paso a paso:
- El proceso de exploración del algoritmo
- Los nodos en la pila (por visitar)
- Los nodos ya explorados (visitados)
- La trayectoria final encontrada

## 🎯 Ejemplo

El programa incluye un ejemplo con:
- **Punto inicial**: (-19, -19)
- **Punto objetivo**: (18, 15)
- **Obstáculos**:
  - Triángulo en la esquina inferior izquierda
  - Trapecio en el centro-derecha
  - Hexágono en el centro-inferior

## 👨‍💻 Autor

**Luis Fernando Contreras Matla**

## 📚 Información Académica

Esta práctica fue desarrollada como parte de la Experiencia Educativa:

**Materia:** Introducción a la Inteligencia Artificial

**Universidad:** Universidad Veracruzana

**Facultad:** Ingeniería Eléctrica y Electrónica

**Docente:** Luis Felipe Marín Urias

## 📄 Licencia

Este proyecto es de código abierto y está disponible para uso educativo.

