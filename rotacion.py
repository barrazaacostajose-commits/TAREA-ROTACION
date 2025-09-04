import numpy as np

def rot_x(x: float, y: float, z: float, angulo: float):
    """
    Rota un punto en 3D alrededor del eje X.

    Parameters:
    x (float): coordenada X del punto
    y (float): coordenada Y del punto
    z (float): coordenada Z del punto
    angulo (float): ángulo de rotación en radianes

    Returns:
    np.ndarray: vector rotado
    """
    p = np.array([x, y, z])
    R = np.array([
        [1, 0, 0],
        [0, np.cos(angulo), -np.sin(angulo)],
        [0, np.sin(angulo),  np.cos(angulo)]
    ])
    return R @ p

def rot_y(x: float, y: float, z: float, angulo: float):
    """
    Rota un punto en 3D alrededor del eje Y.

    Parameters:
    x (float): coordenada X del punto
    y (float): coordenada Y del punto
    z (float): coordenada Z del punto
    angulo (float): ángulo de rotación en radianes

    Returns:
    np.ndarray: vector rotado
    """
    p = np.array([x, y, z])
    R = np.array([
        [ np.cos(angulo), 0, np.sin(angulo)],
        [0, 1, 0],
        [-np.sin(angulo), 0, np.cos(angulo)]
    ])
    return R @ p

def rot_z(x: float, y: float, z: float, angulo: float):
    """
    Rota un punto en 3D alrededor del eje Z.

    Parameters:
    x (float): coordenada X del punto
    y (float): coordenada Y del punto
    z (float): coordenada Z del punto
    angulo (float): ángulo de rotación en radianes

    Returns:
    np.ndarray: vector rotado
    """
    p = np.array([x, y, z])
    R = np.array([
        [np.cos(angulo), -np.sin(angulo), 0],
        [np.sin(angulo),  np.cos(angulo), 0],
        [0, 0, 1]
    ])
    return R @ p

def rotar(x: float, y: float, z: float, angulo: float, eje: str):
    """
    Rota un punto en 3D alrededor del eje indicado (x, y o z).

    Parameters:
    x (float): coordenada X del punto
    y (float): coordenada Y del punto
    z (float): coordenada Z del punto
    angulo (float): ángulo de rotación en radianes
    eje (str): eje de rotación ("x", "y", "z")

    Returns:
    np.ndarray: vector rotado
    """
    if eje == "x":
        return rot_x(x, y, z, angulo)
    if eje == "y":
        return rot_y(x, y, z, angulo)
    if eje == "z":
        return rot_z(x, y, z, angulo)

# --- Código simple y directo ---
x = float(input("Ingrese coordenada X: "))
y = float(input("Ingrese coordenada Y: "))
z = float(input("Ingrese coordenada Z: "))
angulo = np.radians(float(input("Ingrese ángulo en grados: ")))
eje = input("Ingrese eje de rotación (x, y, z): ").lower()

resultado = rotar(x, y, z, angulo, eje)

# Redondear para mostrar números limpios
resultado_redondeado = np.round(resultado, 0)
print("Vector rotado:", resultado_redondeado)







