import numpy as np
import matplotlib.pyplot as plt

# Given Parameters
r_current = 9.9
P1 = 90  # kPa
T1 = 306  # K
q_in = 713  # kJ/kg
r_start, r_end = 11, 27
R = 0.287  # kJ/kg.K
cv = 0.718 # kJ/kg.K (constant specific heat approximation for plotting)
k = 1.4

# --- 1. Parametric Study (r1 to r2) ---
r_values = np.linspace(r_start, r_end, 50)
w_net_values = []
eta_values = []

for r in r_values:
    # Using constant specific heat approximation for trend visualization
    eta = 1 - (1 / r**(k-1))
    w_net = eta * q_in
    eta_values.append(eta * 100)
    w_net_values.append(w_net)

fig, ax1 = plt.subplots(figsize=(8, 5))
ax1.set_xlabel('Compression Ratio (r)')
ax1.set_ylabel('Net Work Output (kJ/kg)', color='tab:blue')
ax1.plot(r_values, w_net_values, color='tab:blue', label='Net Work')
ax1.tick_params(axis='y', labelcolor='tab:blue')

ax2 = ax1.twinx()
ax2.set_ylabel('Thermal Efficiency (%)', color='tab:red')
ax2.plot(r_values, eta_values, color='tab:red', linestyle='dashed', label='Efficiency')
ax2.tick_params(axis='y', labelcolor='tab:red')

plt.title(f'Effect of Compression Ratio ($r_1={r_start}$ to $r_2={r_end}$)')
fig.tight_layout()
plt.show()

# --- 2. P-v and T-s Diagrams for r = 9.9 ---
# State 1
v1 = R * T1 / P1
# State 2
v2 = v1 / r_current
T2 = T1 * (r_current**(k-1))
P2 = P1 * (r_current**k)
# State 3
v3 = v2
T3 = T2 + (q_in / cv)
P3 = P2 * (T3 / T2)
# State 4
v4 = v1
T4 = T3 * (1 / r_current**(k-1))
P4 = P3 * (1 / r_current**k)

# Generate compression/expansion curves
v_comp = np.linspace(v2, v1, 100)
P_comp = P1 * (v1 / v_comp)**k
v_exp = np.linspace(v3, v4, 100)
P_exp = P3 * (v3 / v_exp)**k

plt.figure(figsize=(10, 4))

# P-v Diagram
plt.subplot(1, 2, 1)
plt.plot(v_comp, P_comp, 'b')  # 1-2
plt.plot([v2, v3], [P2, P3], 'r')  # 2-3
plt.plot(v_exp, P_exp, 'g')  # 3-4
plt.plot([v4, v1], [P4, P1], 'k')  # 4-1
plt.text(v1, P1, ' 1', fontsize=12)
plt.text(v2, P2, ' 2', fontsize=12)
plt.text(v3, P3, ' 3', fontsize=12)
plt.text(v4, P4, ' 4', fontsize=12)
plt.xlabel('Specific Volume $v$ (m$^3$/kg)')
plt.ylabel('Pressure $P$ (kPa)')
plt.title('P-v Diagram')
plt.grid(True)

# T-s Diagram (Using s2-s1 = 0)
s1 = 0
s2 = s1
s3 = s2 + cv * np.log(T3/T2)
s4 = s3
s_heating = np.linspace(s2, s3, 50)
T_heating = T2 * np.exp((s_heating - s2) / cv)
s_cooling = np.linspace(s4, s1, 50)
T_cooling = T4 * np.exp((s_cooling - s4) / cv)

plt.subplot(1, 2, 2)
plt.plot([s1, s2], [T1, T2], 'b')  # 1-2
plt.plot(s_heating, T_heating, 'r')  # 2-3
plt.plot([s3, s4], [T3, T4], 'g')  # 3-4
plt.plot(s_cooling, T_cooling, 'k')  # 4-1
plt.text(s1, T1, ' 1', fontsize=12)
plt.text(s2, T2, ' 2', fontsize=12)
plt.text(s3, T3, ' 3', fontsize=12)
plt.text(s4, T4, ' 4', fontsize=12)
plt.xlabel('Specific Entropy $s$ (kJ/kg.K)')
plt.ylabel('Temperature $T$ (K)')
plt.title('T-s Diagram')
plt.grid(True)

plt.tight_layout()
plt.show()