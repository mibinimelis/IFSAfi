import numpy as np
import matplotlib.pyplot as plt


# ============================================================
# AFINIDADES
# ============================================================

# w0(x,y) = (0.5*x, 0.5*x + 0.6*y)
A0 = np.array([
    [0.5,  0.0],
    [0.5,  0.6]
])

t0 = np.array([0.0, 0.0])


# w1(x,y) = (0.5*x + 0.5, -0.5*x + 0.9*y + 0.5)
A1 = np.array([
    [0.5,  0.0],
    [-0.5, 0.9]
])

t1 = np.array([0.5, 0.5])


# ============================================================
# FUNCIONES
# ============================================================

def imagen_punto(A, t, p):
    """
    Aplica la afinidad:
    
        p' = A*p + t
    """
    return A @ p + t


def determinante(A):
    """
    Determinante de la parte lineal de la afinidad.
    """
    return abs(np.linalg.det(A))


# ============================================================
# RANDOM ALGORITHM
# ============================================================

def dibujar_fractal(n_puntos=500000, iteraciones_iniciales=100):
    
    afinidades = [A0, A1]
    traslaciones = [t0, t1]

    # --------------------------------------------------------
    # Probabilidades
    # --------------------------------------------------------

    dets = np.array([
        determinante(A0),
        determinante(A1)
    ])

    # Igual que en el programa C:
    # si el determinante es demasiado pequeño,
    # se sustituye por 0.01

    dets[dets < 1e-6] = 0.01

    probabilidades = dets / np.sum(dets)

    print("Determinantes:")
    print(dets)

    print("\nProbabilidades:")
    print(probabilidades)

    # --------------------------------------------------------
    # Punto inicial
    # --------------------------------------------------------

    # Podemos empezar en el punto fijo de w0.
    #
    # Para w0:
    #
    # x = 0.5x
    # y = 0.5x + 0.6y
    #
    # por tanto:
    # (x,y) = (0,0)

    punto = np.array([0.0, 0.0])

    # --------------------------------------------------------
    # Eliminamos las primeras iteraciones
    # para evitar la dependencia del punto inicial
    # --------------------------------------------------------

    for _ in range(iteraciones_iniciales):
        i = np.random.choice(2, p=probabilidades)
        punto = imagen_punto(
            afinidades[i],
            traslaciones[i],
            punto
        )

    # --------------------------------------------------------
    # Array para guardar los puntos
    # --------------------------------------------------------

    puntos = np.empty((n_puntos, 2))

    # --------------------------------------------------------
    # Random Algorithm
    # --------------------------------------------------------

    for k in range(n_puntos):

        # Elegimos aleatoriamente una de las dos afinidades
        i = np.random.choice(2, p=probabilidades)

        # Aplicamos la afinidad
        punto = imagen_punto(
            afinidades[i],
            traslaciones[i],
            punto
        )

        # Guardamos el punto
        puntos[k] = punto

    # --------------------------------------------------------
    # Dibujar
    # --------------------------------------------------------

    plt.figure(figsize=(8, 8))

    plt.scatter(
        puntos[:, 0],
        puntos[:, 1],
        s=0.1,
        marker='.',
        linewidths=0
    )

    plt.xlabel("x")
    plt.ylabel("y")

    plt.title("Atractor IFS - Random Algorithm")

    plt.axis("equal")
    plt.grid(False)

    plt.show()


# ============================================================
# PROGRAMA PRINCIPAL
# ============================================================

if __name__ == "__main__":
    dibujar_fractal(
        n_puntos=500000,
        iteraciones_iniciales=100
    )