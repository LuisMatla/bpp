#se importan las bibliotecas.
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

#límites del espacio de búsqueda.
limitx = (-20, 20)
limity = (-20, 20)

#definimos el triángulo.
class Obstaculo_triangulo():
    def __init__(self, vertices):
        self.vertices = vertices

    #verifica si un punto está dentro del triángulo.
    def in_collision(self, x, y):

        #cálcula el área del triángulo dados sus vértices.
        def area(v1, v2, v3):
            return abs((v1[0] * (v2[1] - v3[1]) + v2[0] * (v3[1] - v1[1]) + v3[0] * (v1[1] - v2[1])) / 2.0)
        
        A = area(self.vertices[0], self.vertices[1], self.vertices[2]) #área del triángulo.
        #áreas de los triángulos formados con el punto y los lados.
        A1 = area((x, y), self.vertices[1], self.vertices[2])
        A2 = area(self.vertices[0], (x, y), self.vertices[2])
        A3 = area(self.vertices[0], self.vertices[1], (x, y))
        return abs(A - (A1 + A2 + A3)) < 1e-10 #verifica si el punto está dentro del triángulo.

#definimos el hexágono.
class Obstaculo_hexagono():
    def __init__(self, center, radius):
        self.center = center
        self.radius = radius
        self.vertices = self.calcularver() 

    #calcula los vértices del hexágono.
    def calcularver(self):
        return [(self.center[0] + self.radius * np.cos(np.pi / 3 * i),
                 self.center[1] + self.radius * np.sin(np.pi / 3 * i)) for i in range(6)]

    #verifica si un punto está dentro del hexágono.
    def in_collision(self, x, y):
        return np.linalg.norm(np.array([x, y]) - np.array(self.center)) <= self.radius

#definimos el trapecio.
class Obstaculo_trapecio():
    def __init__(self, vertices):
        self.vertices = vertices

    #verifica si un punto está dentro del trapecio.
    def in_collision(self, x, y):
        #área de un triángulo dados sus vértices.
        def area(v1, v2, v3):
            return abs((v1[0] * (v2[1] - v3[1]) + v2[0] * (v3[1] - v1[1]) + v3[0] * (v1[1] - v2[1])) / 2.0)
        #suma las áreas de los triángulos formados por el punto y los lados.
        total_area = 0
        for i in range(len(self.vertices)):
            total_area += area(self.vertices[i], 
                               self.vertices[(i+1) % len(self.vertices)], 
                               (x, y))
        #área del trapecio.
        original_area = sum(area(self.vertices[i], 
                                 self.vertices[(i+1) % len(self.vertices)], 
                                 self.vertices[(i+2) % len(self.vertices)]) 
                            for i in range(len(self.vertices)))
        #verifica si las áreas coinciden.
        return abs(total_area - original_area) < 1e-10

class Nodo:
    def __init__(self, pos, papa=None):
        self.pos = pos  #posición del nodo.
        self.papa = papa  #nodo padre.
        self.hijos = []  #lista de nodos hijos.
        self.heuris = 0

    #calcula la heurística del nodo con respecto a una posición objetivo.
    def heuristica(self, goalpos):
        self.heuris = abs(self.pos[0] - goalpos[0]) + abs(self.pos[1] - goalpos[1])

    #genera los hijos del nodo.
    def genera_hijos(self, obstaculos):
        #movimientos posibles.
        movimientos = [
            (self.pos[0], self.pos[1] + 1),
            (self.pos[0] + 1, self.pos[1]), 
            (self.pos[0], self.pos[1] - 1),
            (self.pos[0] - 1, self.pos[1]), 
        ]

        #verifica si la posición está dentro de un obstáculo.
        def obst(pos):
            return any(obs.in_collision(pos[0], pos[1]) for obs in obstaculos)
        
        #genera nodos hijos válidos.
        for pos in movimientos:
            if (limitx[0] <= pos[0] < limitx[1] and 
                limity[0] <= pos[1] < limity[1] and 
                pos not in [n.pos for n in self.hijos] and
                not obst(pos)):
                nuevo_nodo = Nodo(pos, self)
                self.hijos.append(nuevo_nodo)

    #compara nodos basado en la heurística.
    def __lt__(self, otro):
        return self.heuris < otro.heuris

def bpp(nodo_inicio, goalpos, obstaculos):
    visitados = []  #nodos ya visitados.
    por_visitar = [nodo_inicio]  # pila para manejar los nodos (LIFO).
    pasos = []  #lista de pasos para la animación.

    while por_visitar:
        nodo_actual = por_visitar.pop()  #extraer el último nodo de la pila.
        if nodo_actual.pos == goalpos:  #si el nodo actual es el objetivo.
            trayectoria = [nodo_actual]
            padre = nodo_actual.papa
            while padre:
                trayectoria.append(padre)
                padre = padre.papa
            pasos.append(([], [nodo.pos for nodo in visitados]))
            return list(reversed(trayectoria)), pasos

        if nodo_actual.pos not in [n.pos for n in visitados]:  #si no ha sido visitado.
            visitados.append(nodo_actual)  #marcar como visitado,
            pasos.append(([n.pos for n in por_visitar], [n.pos for n in visitados]))
            nodo_actual.genera_hijos(obstaculos)  #generar hijos.
            por_visitar.extend(nodo_actual.hijos)  #agregar hijos a la pila.

    return [], pasos  #si no se encuentra solución.

#obstáculos en el espacio.
obstaculos = [
    Obstaculo_triangulo([(-15, -15), (-10, -10), (-20, -10)]),
    Obstaculo_trapecio([(10, 0), (15, 0), (17, 5), (8, 5)]),
    Obstaculo_hexagono((0, -5), 5)
]
#nodo inicial y la posición objetivo.
inicio = Nodo((-19, -19))
goal = (18, 15)
trayectoria, pasos = bpp(inicio, goal, obstaculos)

#configuración de la gráfica.
fig, ax = plt.subplots(figsize=(6, 6))
ax.set_xlim(-20, 20)
ax.set_ylim(-20, 20)

#dibujar los obstáculos.
def dibujar(canvas):
    for obs in obstaculos:
        if isinstance(obs, Obstaculo_triangulo):
            vertices = obs.vertices + [obs.vertices[0]]
            xs, ys = zip(*vertices)
            canvas.plot(xs, ys, color='pink')
        elif isinstance(obs, Obstaculo_trapecio):
            vertices = obs.vertices + [obs.vertices[0]]
            xs, ys = zip(*vertices)
            canvas.plot(xs, ys, color='orange')
        elif isinstance(obs, Obstaculo_hexagono):
            vertices = obs.vertices + [obs.vertices[0]]  
            xs, ys = zip(*vertices)
            canvas.plot(xs, ys, color='brown')
dibujar(ax)

#actualizar la animación.
def actualizar(frame):
    ax.clear()
    ax.set_xlim(-20, 20)
    ax.set_ylim(-20, 20)
    dibujar(ax)
    
    #inicio, objetivo, y nodos.
    ax.scatter(inicio.pos[0], inicio.pos[1], color="yellow", s=50)
    por_visitar, visitados = frame
    for nodo in por_visitar:
        if nodo != inicio.pos:
            ax.scatter(nodo[0], nodo[1], color="blue", s=50)
    for nodo in visitados:
        if nodo != inicio.pos:
            ax.scatter(nodo[0], nodo[1], color="red", s=50)
    ax.scatter(goal[0], goal[1], color="green", s=50)
    ax.legend(
        handles=[
            plt.Line2D([0], [0], marker='o', color='w', markerfacecolor='yellow', markersize=10, label="inicio"),
            plt.Line2D([0], [0], marker='o', color='w', markerfacecolor='green', markersize=10, label="meta"),
            plt.Line2D([0], [0], marker='o', color='w', markerfacecolor='pink', markersize=10, label="triangulo"),
            plt.Line2D([0], [0], marker='o', color='w', markerfacecolor='orange', markersize=10, label="trapezoide"),
            plt.Line2D([0], [0], marker='o', color='w', markerfacecolor='brown', markersize=10, label="hexagono"),
            plt.Line2D([0], [0], marker='o', color='w', markerfacecolor='blue', markersize=10, label="por visitar"),
            plt.Line2D([0], [0], marker='o', color='w', markerfacecolor='red', markersize=10, label="visitado"),
        ],
        loc="upper left", title="Colores:"
    )
    ax.set_title("Búsqueda en Profundidad Pura (BPP).")
ani = FuncAnimation(fig, actualizar, frames=pasos, repeat=False, interval=1000)
plt.show()