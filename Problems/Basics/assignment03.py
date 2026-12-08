import numpy as np
import matplotlib.pyplot as plt

# Given Parameters
r_fixed = 15.4
P1 = 98  # kPa
T1 = 313  # K
T_max = 2341  # K
q_in = 1514  # kJ/kg
r_start, r_end = 14, 23

# Air properties (Updated to average high-temp specific heats to prevent invalid T3)
Cp = 1.150  # kJ/kg.K
Cv = 0.863  # kJ/kg.K
R = 0.287   # kJ/kg.K
k = Cp / Cv # ~1.333

# --- 1. Parametric Study (r1 to r2) ---
r_values = np.linspace(r_start, r_end, 50)
eta_values = []
v1 = R * T1 / P1

for r in r_values:
    T2 = T1 * (r**(k-1))
    
    # Solve for T3 based on fixed total q_in and T_max
    # q_in = Cv*(T3 - T2) + Cp*(T_max - T3)
    T3 = (Cp * T_max - Cv * T2 - q_in) / R
    
    # Ensure cycle thermodynamic validity
    if T3 < T2 or T3 > T_max:
        eta_values.append(np.nan)
        continue
        
    v2 = v1 / r
    v4 = v2 * (T_max / T3)
    T5 = T_max * (v4 / v1)**(k-1)
    
    q_out = Cv * (T5 - T1)
    eta = 1 - (q_out / q_in)
    eta_values.append(eta * 100)

plt.figure(figsize=(8, 5))
plt.plot(r_values, eta_values, 'b-', label='Efficiency')
plt.xlabel('Compression Ratio (r)')
plt.ylabel('Thermal Efficiency (%)')
plt.title(f'Effect of Compression Ratio ($r_1={r_start}$ to $r_2={r_end}$)')
plt.grid(True)
plt.show()

# --- 2. P-v and T-s Diagrams for r = 15.4 ---
T2_fix = T1 * (r_fixed**(k-1))
P2_fix = P1 * (r_fixed**k)
v2_fix = v1 / r_fixed

T3_fix = (Cp * T_max - Cv * T2_fix - q_in) / R
P3_fix = P2_fix * (T3_fix / T2_fix)
v3_fix = v2_fix

T4_fix = T_max
P4_fix = P3_fix
v4_fix = v3_fix * (T4_fix / T3_fix)

v5_fix = v1
T5_fix = T4_fix * (v4_fix / v5_fix)**(k-1)
P5_fix = P4_fix * (v4_fix / v5_fix)**k

# Compression and Expansion curves
v_comp = np.linspace(v2_fix, v1, 100)
P_comp = P1 * (v1 / v_comp)**k
v_exp = np.linspace(v4_fix, v5_fix, 100)
P_exp = P4_fix * (v4_fix / v_exp)**k

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

# P-v Diagram
ax1.plot(v_comp, P_comp, 'b')  # 1-2
ax1.plot([v2_fix, v3_fix], [P2_fix, P3_fix], 'r')  # 2-3
ax1.plot([v3_fix, v4_fix], [P3_fix, P4_fix], 'orange')  # 3-4
ax1.plot(v_exp, P_exp, 'g')  # 4-5
ax1.plot([v5_fix, v1], [P5_fix, P1], 'k')  # 5-1
ax1.set_xlabel('Specific Volume (m$^3$/kg)')
ax1.set_ylabel('Pressure (kPa)')
ax1.set_title('P-v Diagram')
ax1.grid(True)
ax1.text(v1, P1, ' 1'); ax1.text(v2_fix, P2_fix, ' 2')
ax1.text(v3_fix, P3_fix, ' 3'); ax1.text(v4_fix, P4_fix, ' 4')
ax1.text(v5_fix, P5_fix, ' 5')

# T-s Diagram
s1 = 0
s2 = s1
s3 = s2 + Cv * np.log(T3_fix/T2_fix)
s4 = s3 + Cp * np.log(T4_fix/T3_fix)
s5 = s4
s_heat_v = np.linspace(s2, s3, 50)
T_heat_v = T2_fix * np.exp((s_heat_v - s2) / Cv)
s_heat_p = np.linspace(s3, s4, 50)
T_heat_p = T3_fix * np.exp((s_heat_p - s3) / Cp)
s_cool = np.linspace(s5, s1, 50)
T_cool = T5_fix * np.exp((s_cool - s5) / Cv)

ax2.plot([s1, s2], [T1, T2_fix], 'b')  # 1-2
ax2.plot(s_heat_v, T_heat_v, 'r')  # 2-3
ax2.plot(s_heat_p, T_heat_p, 'orange')  # 3-4
ax2.plot([s4, s5], [T4_fix, T5_fix], 'g')  # 4-5
ax2.plot(s_cool, T_cool, 'k')  # 5-1
ax2.set_xlabel('Specific Entropy (kJ/kg.K)')
ax2.set_ylabel('Temperature (K)')
ax2.set_title('T-s Diagram')
ax2.grid(True)
ax2.text(s1, T1, ' 1'); ax2.text(s2, T2_fix, ' 2')
ax2.text(s3, T3_fix, ' 3'); ax2.text(s4, T4_fix, ' 4')
ax2.text(s5, T5_fix, ' 5')

plt.tight_layout()
plt.show()