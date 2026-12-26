# Name: Charge_and_Discharge_C_bank2

import numpy as np
import matplotlib.pyplot as plt

# ==========================================
# CIRCUIT 2 PARAMETERS: C_bank,2 (Appendix S.V.D)
# ==========================================
V_peak = 25.0       # Peak voltage induced by the generator (V)
V_d = 1.4           # Voltage drop across 1N4148 bridge rectifier (2 diodes)
V_eff = V_peak - V_d # Effective voltage after rectification (23.6 V)
R_lim = 47e3        # Limiting resistor (47 kOhm)
C_bank2 = 220e-6    # Bank 2 capacitance (220 uF)
V_zener2 = 24.0     # Protection Zener diode (24 V)
L_act = 22e-3       # Ferrite actuator coil inductance (22 mH)
R_coil = 1.2        # Estimated parasitic resistance (coil + MOSFETs R_DS(on), Ohm)

tau_charge = R_lim * C_bank2  # Charging time constant = 10.34 s

# Charge Simulation (0 to 50 seconds to reach >99% charge)
t_c2 = np.linspace(0, 50, 1000)
v_c2 = V_eff * (1 - np.exp(-t_c2 / tau_charge))
v_c2 = np.minimum(v_c2, V_zener2)

# Resonant RLC Discharge Simulation (half-period pi * sqrt(L*C) ~ 6.91 ms)
V0_2 = v_c2[-1]  # Initial discharge voltage (~23.4 V)
alpha = R_coil / (2 * L_act)
omega_0 = 1 / np.sqrt(L_act * C_bank2)
omega_d = np.sqrt(omega_0**2 - alpha**2)
t_half_period = np.pi / omega_d  # Time to zero-crossing (~ 6.91 ms)

t_d2 = np.linspace(0, 0.015, 1000)  # 15 ms window
v_d2 = np.zeros_like(t_d2)
i_d2 = np.zeros_like(t_d2)

for idx, t in enumerate(t_d2):
    if t <= t_half_period:
        # Underdamped oscillatory discharge across L_act
        v_d2[idx] = V0_2 * np.exp(-alpha * t) * (np.cos(omega_d * t) + (alpha / omega_d) * np.sin(omega_d * t))
        i_d2[idx] = (V0_2 / (omega_d * L_act)) * np.exp(-alpha * t) * np.sin(omega_d * t)
    else:
        # Interruption by optical sensor S2 / freewheeling diodes before theta = 0
        v_d2[idx] = 0.0
        i_d2[idx] = 0.0

# ==========================================
# FIGURE GENERATION (2 PANELS)
# ==========================================
plt.rcParams['savefig.dpi'] = 300
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5), dpi=100)
fig.suptitle('Circuit 2 ($C_{bank,2}$ — 24 V Power Actuation Bus) in UHV', fontsize=13, fontweight='bold')

# Panel 1: Charge
ax1.plot(t_c2, v_c2, color='#1f77b4', linewidth=2.2, label='Voltage across $C_{bank,2}$ ($220\\,\\mu\\mathrm{F}$)')
ax1.axhline(V_zener2, color='#d62728', linestyle='--', linewidth=1.2, label='Zener Limit ($24.0\\,\\mathrm{V}$)')
ax1.axvline(tau_charge, color='gray', linestyle=':', linewidth=1.2, label=f'$1\\tau = {tau_charge:.2f}\\,\\mathrm{{s}}$ ($63.2\\%$)')
ax1.set_title('Charging Phase ($R_{lim} = 47\\,\\mathrm{k}\\Omega$, $\\tau = 10.34\\,\\mathrm{s}$)')
ax1.set_xlabel('Time (s)')
ax1.set_ylabel('Terminal Voltage (V)')
ax1.set_xlim(0, 50)
ax1.set_ylim(0, 26)
ax1.grid(True, linestyle='--', alpha=0.5)
ax1.legend(loc='lower right')

# Panel 2: Discharge (Voltage and Current Pulse)
ax2_twin = ax2.twinx()
l1 = ax2.plot(t_d2 * 1000, v_d2, color='#ff7f0e', linewidth=2.2, label='Voltage $C_{bank,2}$ (V)')
l2 = ax2_twin.plot(t_d2 * 1000, i_d2, color='#9467bd', linestyle='-.', linewidth=2.0, label='Pulse current $L_{act}$ (A)')
ax2.axvline(t_half_period * 1000, color='gray', linestyle=':', linewidth=1.2, label=f'Half-period $\\pi\\sqrt{{LC}} = {t_half_period*1000:.2f}\\,\\mathrm{{ms}}$')

ax2.set_title('Resonant Discharge Phase in Coil ($L_{act} = 22\\,\\mathrm{mH}$)')
ax2.set_xlabel('Time (ms)')
ax2.set_ylabel('Terminal Voltage (V)', color='#ff7f0e')
ax2_twin.set_ylabel('Coil Current (A)', color='#9467bd')
ax2.set_xlim(0, 15)
ax2.set_ylim(-2, 26)
ax2_twin.set_ylim(-0.2, 2.8)
ax2.grid(True, linestyle='--', alpha=0.5)

# Combine legends from both axes
lines = l1 + l2
labels = [l.get_label() for l in lines]
ax2.legend(lines, labels, loc='upper right')

plt.tight_layout()
plt.show()
