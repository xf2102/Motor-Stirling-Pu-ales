import numpy as np
import matplotlib.pyplot as plt

# Principios del motor 

#Temperatura en kelvin
T_H = 600.0  # Temperatura del foco caliente
T_C = 300.0  # Temperatura del foco frio

# Constantes del motor
V_s = 20.0 * 1e-6  # Volumen del barrido (m^3)
V_d = 10.0 * 1e-6  # Volumen del desplazamiento (m^3)
V_c = 2.0 * 1e-6   # Volumen del espacio muerto (m^3)

#Águlo fase 
alpha = np.pi / 2  # Ángulo de fase entre los pistones (radianes)

#Constantes Físicas 
R = 8.314  # Constante de los gases ideales (J/(mol·K))
P_atm = 101325.0  # Presión atmosférica (Pa)

#Cálculo de moles en aire 
#Volumen de V_s + V_d
V_total = V_s + V_d
T_t = (T_H + T_C) / 2  # Temperatura promedio (K)
n = (P_atm * V_total) / (R * T_t)  # Número de moles de aire

#Vector de ángulos
theta = np.linspace(0, 2 * np.pi, 360)

#Ecuaciones de volumen
#V_E=Volumen de expansión
#V_c=Volumen de compresión
V_E = V_c + (V_s / 2) * (1-np.cos(theta))
V_C = V_c + (V_d / 2) * (1-np.cos(theta - alpha))
V_total= V_E + V_C + V_d #Volumen total

#Temperatura efectiva 
T_r = (T_H -T_C) / np.log(T_H / T_C)

#Cálculo de presión
deno = (V_E / T_H) + (V_C / T_C) + (V_d / T_r)
P = (n * R) / deno

#Trabajo Neto
W_net = np.trapz(P, V_total)

#Conversiones gráficas
P_kPa = P / 1000.0
V_cc = V_total * 1e6

#Gráficas
print(f"----SIMULACIÓN MOTOR STIRLING ----")
print(f"Temperatura Caliente (T_H): {T_H} K")
print(f"Temperatura Fría (T_C): {T_C} K")
print(f"Volumen de Barrido (V_s): {V_s*1e6: .1f} cc")
print(f"Trabajo neto por ciclo: {W_net:.4f} J")
print(f"Potencia estimada a 500 RPM: {(W_net * 500/60):.2f} W")

#Gráfica P-V
plt.figure(figsize=(10,6))
plt.plot(V_cc, P_kPa, lw=2, color= 'blue')
plt.title('Diagrama P-V del Motor Stirling')
plt.xlabel('Volumen Total (cm³)')
plt.ylabel('Presión (kPa)')
plt.grid(True, alpha=0.3)

#Flechas de Dirección 
idx_a = 90
idx_b = 270
plt.annotate('', xy=(V_cc[idx_a], P_kPa[idx_a]), 
             xytext=(V_cc[idx_a-10], P_kPa[idx_a-10]),
                arrowprops=dict(arrowstyle='->', color='red', lw=2))
plt.annotate('', xy=(V_cc[idx_b], P_kPa[idx_b]) ,
             xytext=(V_cc[idx_b-10], P_kPa[idx_b-10]),
                arrowprops=dict(arrowstyle='->', color='blue', lw=2))

plt.fill(V_cc,P_kPa, color='black', alpha=0.1)
plt.show()
#Gráfica 2: Volúmenes vs Ángulo
fig,ax1 = plt.subplots(figsize=(12,5))
color = 'tab:green' 
ax1.set_xlabel('Ángulo cigueñal (grados)')
ax1.set_ylabel('Preseión (kPa)', color=color)
ax1.plot(np.degrees(theta), P_kPa, color=color, lw=2, label='Presión')
ax1.tick_params(axis='y', labelcolor=color)
ax1.grid(True, alpha=0.3)
ax2 = ax1.twinx()
color = 'tab:purple'
ax2.set_ylabel('Volumen Total (cm³)', color=color)
ax2.plot(np.degrees(theta), V_cc, color=color, lw=2, linestyle='--', label='Volumen Total')
ax2.tick_params(axis='y', labelcolor=color)

plt.title('Presión y Volumen vs Ángulo')
fig.tight_layout()
plt.show()
