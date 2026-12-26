# Power Actuation Bus ($C_{\text{bank},2}$) — Charge and Resonant RLC Discharge Simulation

This component implements the analytical modeling and transient simulation for the **24 V power actuation capacitor bank (\(C_{\text{bank},2}\))** in an ultra-high vacuum (UHV) environment. It characterizes slow RC energy accumulation and high-current underdamped RLC discharge pulses driving an inductive ferrite actuator coil.

## 📊 Visual Output

The script renders a two-panel analytical figure covering energy storage and pulse delivery:
* **Charging Phase (\(R_{\text{lim}} = 47\,\text{k}\Omega\), \(\tau = 10.34\,\text{s}\)):** Tracks capacitor charging over a \(50\,\text{s}\) interval up to \(>99\%\) of the rectified source potential (\(23.6\,\text{V}\)), indicating the \(1\tau\) (\(63.2\%\)) milestone and the \(24.0\,\text{V}\) Zener protection limit.
* **Resonant Discharge Phase in Coil (\(L_{\text{act}} = 22\,\text{mH}\)):** Dual-axis plot over a \(15\,\text{ms}\) window showing the underdamped capacitor voltage decay alongside the pulsed coil current \(I_{L_{\text{act}}}(t)\) up to the zero-crossing half-period (\(\pi\sqrt{LC} \approx 6.91\,\text{ms}\)), where optical sensor S2 / freewheeling diodes interrupt current reversal.

## 🛠️ Technical Details & Specifications

* **Mathematical Foundations:** Solves the underdamped series RLC differential equation with damping factor \(\alpha = R_{\text{coil}} / (2L_{\text{act}})\), natural frequency \(\omega_0 = 1/\sqrt{L_{\text{act}} C_{\text{bank},2}}\), and damped frequency \(\omega_d = \sqrt{\omega_0^2 - \alpha^2}\) accounting for parasitic coil and MOSFET \(R_{\text{DS(on)}}\) resistance (\(1.2\,\Omega\)).
* **Core Dependencies:** `numpy`, `matplotlib`.
* **Execution Paradigm:** Generates high-resolution (`300 dpi`) dual-panel plots with synchronized twin y-axes (`twinx`) for voltage-current phase inspection.

## 🚀 Quick Start

1. Ensure you have the dependencies installed:
   ```bash
   pip install numpy matplotlib
   ```

2. Run the computational script:
   ```bash
   python power_bus_resonant_rlc_discharge.py
   ```

## ⚖️ Legal Notice & Institutional Disclaimer

### Copyright & Intellectual Property
**Second Edition: Expanded and Revised**
© 2026, Javier Hidalgo Fernández. All rights reserved.
**ISBN:** 979-81-5319-284-0 
**D.L.:** CO 2406-2026

Without the written authorization of the copyright holder, the reproduction of this work, in whole or in part, is strictly prohibited. This explicitly includes the extraction, isolation, translation, or reuse for commercial purposes of the all-original Python source code scripts, and technical illustrations.

### Institutional Disclaimer & Academic Independence Statement
This academic work is an independent development that builds upon the public solution to the “Week 15: Maximal gravity” problem authored by David Morin (Department of Physics, Harvard University) on December 23, 2002. The simulations and adaptations to the electric field presented herein were designed, coded, and executed independently using Python, without the intervention of the original author.  This publication is an independent academic endeavor and is not affiliated with, sponsored by, or endorsed by David Morin or Harvard University.

### Digital Registry & Indexing
This volume and its associated technical supplements are officially registered in the **Safe Creative** international copyright registry under the verification tracking code: `2612208007842`. 

In strict compliance with global Open Science paradigms, the preliminary research manuscripts, source datasets, and executable computational models linked to this monograph are permanently archived and indexed for scholarly review across international scientific repositories, including **Zenodo (CERN)** and the **ResearchGate Scientific Network**.

* **Zenodo (CERN):** *https://zenodo.org/search?q=metadata.creators.person_or_org.name%3A%22Hidalgo%20Fern%C3%A1ndez%2C%20Javier%22&l=list&p=1&s=10&sort=bestmatch*

* **ResearchGate:**
*https://www.researchgate.net/profile/Javier-Hidalgo-Fernandez-2*

## 📄 Open-Source Code License

The computational Python source code contained in this repository is distributed openly under the **Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International License (CC BY-NC-ND 4.0)**.

Under the explicit legal provisions of this Creative Commons framework:
* **Attribution (BY):** You must give appropriate credit, provide a link to the license, and indicate if changes were made.
* **Non-Commercial (NC):** You may not use this material or the underlying source code for commercial purposes, commercial distributions, or direct financial gain.
* **No-Derivatives (ND):** If you remix, transform, or build upon the material, you may not distribute the modified material or derivative source code.
