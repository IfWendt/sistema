import matplotlib
matplotlib.use("TkAgg")  # backend estável para animações locais
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib.animation import FuncAnimation
import itertools # para o loop infinito

# --- Configuração física (unidades simplificadas) ---
R_terra = 1.0       # raio da órbita da Terra (unidade astronômica simplificada)
R_lua = 0.2         # distância Terra-Lua (escala aumentada para visualizar)
T_terra = 365.0     # período da Terra (dias)
T_lua = 27.3        # período da Lua (dias)

# --- Parâmetros de simulação ---
n_frames = 500
tempo = np.linspace(0, 2*np.pi, n_frames)

# --- Cálculo das posições ---
# Terra em torno do Sol (plano XY)
x_terra = R_terra * np.cos(tempo)
y_terra = R_terra * np.sin(tempo)
z_terra = np.zeros_like(tempo)

# Lua em torno da Terra (movimento relativo)
x_lua = x_terra + R_lua * np.cos(tempo * (T_terra / T_lua))
y_lua = y_terra + R_lua * np.sin(tempo * (T_terra / T_lua))
z_lua = np.zeros_like(tempo)

# --- Criação da figura 3D ---
fig = plt.figure(figsize=(8,8))
ax = fig.add_subplot(111, projection='3d')
ax.set_facecolor("black")

# Limites e aparência
ax.set_xlim(-1.5, 1.5)
ax.set_ylim(-1.5, 1.5)
ax.set_zlim(-0.5, 0.5)
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
ax.set_title("Modelo 3D Numérico - Terra e Lua")

# --- Desenho inicial ---
sol, = ax.plot([0], [0], [0], marker='o', color='yellow', markersize=12, label="Sol")
terra, = ax.plot([], [], [], marker='o', color='blue', markersize=8, label="Terra")
lua, = ax.plot([], [], [], marker='o', color='white', markersize=4, label="Lua")

# Trilhas
trilha_terra, = ax.plot([], [], [], color='blue', alpha=0.4)
trilha_lua, = ax.plot([], [], [], color='white', alpha=0.4)

ax.legend()

# --- Função de animação ---
def update(i):
    # atualizar posições
    terra.set_data([x_terra[i]], [y_terra[i]])
    terra.set_3d_properties([z_terra[i]])
    
    lua.set_data([x_lua[i]], [y_lua[i]])
    lua.set_3d_properties([z_lua[i]])
    
    # atualizar trilhas
    trilha_terra.set_data(x_terra[:i], y_terra[:i])
    trilha_terra.set_3d_properties(z_terra[:i])
    
    trilha_lua.set_data(x_lua[:i], y_lua[:i])
    trilha_lua.set_3d_properties(z_lua[:i])
    
    return terra, lua, trilha_terra, trilha_lua


# --- Criar animação com loop infinito ---
ani = FuncAnimation(
    fig,
    update,
    frames=itertools.cycle(range(n_frames)),  # repete para sempre
    interval=30,  # velocidade (ms entre frames)
    blit=False,
    repeat=True   # garante loop
)

plt.show()
