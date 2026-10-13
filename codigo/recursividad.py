def factorial(n: int) -> int:
    if n < 0:
        raise ValueError('n debe ser no negativo.')
    if n == 0:
        return 1
    return n * factorial(n - 1)

def fibonacci(n: int) -> int:
    if n < 0:
        raise ValueError('n debe ser no negativo.')
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def graficar_traza_fibonacci(n: int) -> None:
    """Muestra el árbol de llamadas recursivas de Fibonacci."""
    if n < 0:
        raise ValueError('n debe ser no negativo.')

    import matplotlib.pyplot as plt

    nodos = []
    conexiones = []
    estados_pila = []
    pila = []

    def construir_arbol(valor: int, nivel: int = 0, padre=None) -> int:
        indice = len(nodos)
        nodos.append((valor, nivel))
        pila.append(valor)
        estados_pila.append(pila.copy())
        if padre is not None:
            conexiones.append((padre, indice))

        if valor > 1:
            construir_arbol(valor - 1, nivel + 1, indice)
            construir_arbol(valor - 2, nivel + 1, indice)
        pila.pop()
        return indice

    construir_arbol(n)

    posiciones = {}
    niveles = {}
    for indice, (_, nivel) in enumerate(nodos):
        niveles.setdefault(nivel, []).append(indice)
    for nivel, indices in niveles.items():
        separacion = 1 / (len(indices) + 1)
        for posicion, indice in enumerate(indices, 1):
            posiciones[indice] = (posicion * separacion, -nivel)

    figura, (eje, eje_pila) = plt.subplots(
        1, 2,
        figsize=(max(12, n + 8), max(5, n + 2)),
        gridspec_kw={'width_ratios': (3, 2)}
    )
    for padre, hijo in conexiones:
        x1, y1 = posiciones[padre]
        x2, y2 = posiciones[hijo]
        eje.plot((x1, x2), (y1, y2), color='gray', linewidth=1)

    for indice, (valor, _) in enumerate(nodos):
        x, y = posiciones[indice]
        eje.scatter(x, y, s=900, color='lightgreen' if valor <= 1 else 'skyblue',
                    edgecolors='black', zorder=2)
        eje.text(x, y, f'F({valor})', ha='center', va='center', zorder=3)

    eje.set_title(f'Traza recursiva de Fibonacci({n})')
    eje.axis('off')

    eje_pila.set_title('Pila de llamadas')
    eje_pila.set_xlabel('Profundidad')
    eje_pila.set_ylabel('Llamada')
    profundidad_maxima = max((len(estado) for estado in estados_pila), default=1)
    for llamada, estado in enumerate(estados_pila):
        for profundidad, valor in enumerate(estado):
            eje_pila.text(
                profundidad, llamada, f'F({valor})',
                ha='center', va='center',
                bbox={
                    'boxstyle': 'round,pad=0.35',
                    'facecolor': 'lightgreen' if valor <= 1 else 'skyblue',
                    'edgecolor': 'black'
                }
            )
    eje_pila.set_xlim(-0.75, profundidad_maxima - 0.25)
    eje_pila.set_ylim(-1, len(estados_pila))
    eje_pila.set_yticks(range(len(estados_pila)))
    eje_pila.grid(axis='y', linestyle=':', alpha=0.5)
    figura.tight_layout()
    plt.show()


graficar_traza_fibonacci(4)