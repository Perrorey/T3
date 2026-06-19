m = [
    [1,1,1,1,0,1,1,1,1],
    [-2,0,0,-1,0,1,0,1,0],
    [1,1,0,1,1,1,0,1,0],
    [0,1,0,-1,0,0,0,-1,0],
    [1,1,1,1,1,1,1,1,0],
    [-1,0,0,0,0,0,0,1,1],
    [1,1,1,1,-1,1,1,1,0],
    [1,0,0,1,0,1,0,1,0],
    [1,1,-1,1,1,1,0,1,1]
]

ini, fin = (8,0), (0,0)
vidas = 3
movs = [(1,0),(0,1),(-1,0),(0,-1)]  # abajo, derecha, arriba, izquierda
n = 9
vis = [[False]*n for _ in range(n)]
camino = []

print("LABERINTO ORIGINAL:")
print("  F=fin  I=inicio  0=bloqueado  -1/-2=pierde vidas")
for i in range(n):
    for j in range(n):
        if (i,j)==ini: print("I", end=" ")
        elif (i,j)==fin: print("F", end=" ")
        else: print(m[i][j], end=" ")
    print()
print()

def bt(f,c,v,paso):
    if f<0 or f>=n or c<0 or c>=n or vis[f][c] or m[f][c]==0:
        return False
    costo = m[f][c]
    vr = v + costo
    if vr <= 0:
        print(f"  X ({f},{c}) valor={costo} -> muere (vidas={v}->{vr})")
        return False
    vis[f][c] = True
    camino.append((f,c))
    print(f"Paso {paso}: ({f},{c}) vidas {v}->{vr}")
    if (f,c)==fin:
        return True
    for df,dc in movs:
        if bt(f+df,c+dc,vr,paso+1):
            return True
    vis[f][c] = False
    camino.pop()
    return False

print("RESOLVIENDO...")
ok = bt(ini[0],ini[1],vidas,1)
print()

if ok:
    print("RATON LOGRA SALIR!")
    print(f"Camino: {len(camino)} pasos")
    print("Matriz con ruta:")
    for i in range(n):
        for j in range(n):
            if (i,j) in camino:
                print("*", end=" ")
            elif (i,j)==ini: print("I", end=" ")
            elif (i,j)==fin: print("F", end=" ")
            else: print(m[i][j], end=" ")
        print()
else:
    print("NO HAY SALIDA")