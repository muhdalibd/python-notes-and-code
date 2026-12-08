import numpy as np
import matplotlib.pyplot as plt

# Given Constants and Parameters
r_fixed = 23.2
P1 = 100  # kPa
T1 = 299  # K
T3 = 2215 # K
r_start, r_end = 23, 27

# Air properties
Cp = 1.005 # kJ/kg.K
Cv = 0.718 # kJ/kg.K
R = 0.287  # kJ/kg.K
k = 1.4

# --- 1. Parametric Study ---
r_vals = np.linspace(r_start, r_end, 50)
wnet_vals = []
mep_vals = []
eta_vals = []
v1 = R * T1 / P1

for r in r_vals:
    v2 = v1 / r
    T2 = T1 * (r**(k-1))
    
    # Check physical limit: max temp must be > T2
    if T3 <= T2:
        continue
        
    rc = T3 / T2
    v3 = v2 * rc
    v4 = v1
    T4 = T3 * (v3/v4)**(k-1)
    
    qin = Cp * (T3 - T2)
    qout = Cv * (T4 - T1)
    wnet = qin - qout
    eta = (wnet / qin) * 100
    mep = wnet / (v1 - v2)
    
    wnet_vals.append(wnet)
    mep_vals.append(mep)
    eta_vals.append(eta)

fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(15, 4))
ax1.plot(r_vals, wnet_vals, 'b-')
ax1.set_xlabel('Compression Ratio (r)')
ax1.set_ylabel('Net Work Output (kJ/kg)')
ax1.grid(True)

ax2.plot(r_vals, mep_vals, 'r-')
ax2.set_xlabel('Compression Ratio (r)')
ax2.set_ylabel('MEP (kPa)')
ax2.grid(True)

ax3.plot(r_vals, eta_vals, 'g-')
ax3.set_xlabel('Compression Ratio (r)')
ax3.set_ylabel('Thermal Efficiency (%)')
ax3.grid(True)

plt.tight_layout()
plt.show()

# --- 2. T-s and P-v Diagrams for r = 23.2 ---
v2_fix = v1 / r_fixed
T2_fix = T1 * (r_fixed**(k-1))
P2_fix = P1 * (r_fixed**k)
rc_fix = T3 / T2_fix
v3_fix = v2_fix * rc_fix
P3_fix = P2_fix
v4_fix = v1
T4_fix = T3 * (v3_fix/v4_fix)**(k-1)
P4_fix = P3_fix * (v3_fix/v4_fix)**k

# Curves
v_comp = np.linspace(v2_fix, v1, 100)
P_comp = P1 * (v1 / v_comp)**k
v_exp = np.linspace(v3_fix, v4_fix, 100)
P_exp = P3_fix * (v3_fix / v_exp)**k

plt.figure(figsize=(10, 4))

# P-v Diagram
plt.subplot(1, 2, 1)
plt.plot(v_comp, P_comp, 'b') # 1-2
plt.plot([v2_fix, v3_fix], [P2_fix, P3_fix], 'r') # 2-3
plt.plot(v_exp, P_exp, 'g') # 3-4
plt.plot([v4_fix, v1], [P4_fix, P1], 'k') # 4-1
plt.text(v1, P1, ' 1', fontsize=12)
plt.text(v2_fix, P2_fix, ' 2', fontsize=12)
plt.text(v3_fix, P3_fix, ' 3', fontsize=12)
plt.text(v4_fix, P4_fix, ' 4', fontsize=12)
plt.xlabel('Specific Volume (m$^3$/kg)')
plt.ylabel('Pressure (kPa)')
plt.title(f'P-v Diagram (r={r_fixed})')
plt.grid(True)

# T-s Diagram
s1 = 0
s2 = s1
s3 = s2 + Cp * np.log(T3/T2_fix) - R * np.log(P3_fix/P2_fix) # P3=P2 so ln(1)=0
s4 = s3
s_heating = np.linspace(s2, s3, 50)
T_heating = T2_fix * np.exp((s_heating - s2) / Cp)
s_cooling = np.linspace(s4, s1, 50)
T_cooling = T4_fix * np.exp((s_cooling - s4) / Cv)

plt.subplot(1, 2, 2)
plt.plot([s1, s2], [T1, T2_fix], 'b') # 1-2
plt.plot(s_heating, T_heating, 'r') # 2-3
plt.plot([s3, s4], [T3, T4_fix], 'g') # 3-4
plt.plot(s_cooling, T_cooling, 'k') # 4-1
plt.text(s1, T1, ' 1', fontsize=12)
plt.text(s2, T2_fix, ' 2', fontsize=12)
plt.text(s3, T3, ' 3', fontsize=12)
plt.text(s4, T4_fix, ' 4', fontsize=12)
plt.xlabel('Entropy (kJ/kg.K)')
plt.ylabel('Temperature (K)')
plt.title(f'T-s Diagram (r={r_fixed})')
plt.grid(True)

plt.tight_layout()
plt.show()