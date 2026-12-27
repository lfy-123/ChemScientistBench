# Triplet-to-singlet electronic connections in Ph-mP, Na-mP, An-mP and Py-mP

Upper-triplet/singlet connections are electronically possible in all four molecules, but neither direct T1 resonance nor a unique kinetic pathway is established. Aromatic substitution adds local excitations and changes local/CT competition; An and Py develop robust appendage-local T1 states. S1 and the identity of its neighboring triplets are functional dependent, particularly for charge transfer.

## Calculation and definitions

The complete input graphs were preserved, including all H atoms. ETKDGv3/MMFF94s screening was followed by GFN2-xTB optimization of three candidates per molecule and selection of the lowest GFN energy. Each selected neutral singlet was refined with density-fitted B3LYP/def2-SVP (PySCF 2.13.1, ASE BFGS, max force <0.02 eV/Å). No Hessian or global-minimum claim is made. Six singlets and ten triplets were then calculated with TDA-B3LYP and TDA-CAM-B3LYP/def2-SVP at that same geometry. The earlier B3LYP/GFN-geometry responses are retained as screening and geometry checks, not mixed into the final energy tables. SCF tolerance 1e-9 Eh, response tolerance 1e-7 Eh, grid level 3; all SCF/response roots converged. Each quantum job used 12 CPU threads and 48000 MiB; independent jobs were queued within 48 cores. Temperature is not a parameter of these vertical electronic energies. THF 1e-5 M is measurement context only; no comparison to solution emission or relaxed excitation energies is made.

All energies below are vertical eV above the same method’s S0 energy at a molecule’s common B3LYP S0 geometry. Oscillator strengths f are dimensionless S0→Sn length-gauge values. The triplet response has no spin-allowed singlet-reference oscillator strength assigned.

Let X be the TDA occupied–virtual amplitude matrix normalized to unit Frobenius norm. In symmetric Löwdin AO coordinates, D=S^(1/2) Cocc X Cvirt^T S^(1/2), also normalized to unit Frobenius norm. Ω_AB=Σ_{μ∈A,ν∈B}|Dμν|²; rows denote hole fragments, columns electron fragments, and Σ_AB Ω_AB=1. Hole/electron contributions are its row/column sums. CT below means Σ_{A≠B}Ω_AB, an explicitly defined interfragment descriptor. It includes interfragment delocalization and is not a measured electron transfer or exact physical CT percentage. All Ω matrices, leading NTO weights and component populations are saved.

The four fragments, always ordered A/L/F/M, are appended aromatic group / para-phenylene linker / phenanthrimidazole framework / N-methylphenyl group. Hydrogen belongs to its bonded heavy atom. Heavy-atom map definitions: Ph A31–36,L1–6,F7–11+19–30,M12–18; Na A1–10,L11–16,F17–21+29–40,M22–28; An A1–14,L15–20,F21–25+33–44,M26–32; Py A1–16,L17–22,F23–27+35–46,M28–34. These definitions cover the whole molecules.

## Physical reference states

| Molecule | Method | S1 (eV) | f(S1) | T1 (eV) | S1−T1 (eV) |
|---|---|---:|---:|---:|---:|
| Ph-mP | B3LYP | 3.5496 | 0.8926 | 2.8070 | 0.7425 |
| Ph-mP | CAM-B3LYP | 4.0871 | 0.8271 | 3.0110 | 1.0761 |
| Na-mP | B3LYP | 3.5255 | 0.5983 | 2.8320 | 0.6935 |
| Na-mP | CAM-B3LYP | 4.1290 | 0.6015 | 2.9395 | 1.1896 |
| An-mP | B3LYP | 3.1263 | 0.1350 | 2.0114 | 1.1148 |
| An-mP | CAM-B3LYP | 3.7123 | 0.4473 | 2.0822 | 1.6301 |
| Py-mP | B3LYP | 3.1687 | 0.4986 | 2.2837 | 0.8850 |
| Py-mP | CAM-B3LYP | 3.8741 | 1.2378 | 2.3805 | 1.4936 |

These vertical S1−T1 separations are substantial in every case. They provide no evidence for a simple resonant T1→S1 channel, nor are they relaxed activation energies. Upper triplets are candidates only if populated or otherwise accessed; the present data do not establish thermal promotion from T1.

## State neighborhoods and spatial evidence

The tables deliberately include neighboring levels around the states discussed. h and e list normalized A/L/F/M contributions; CT is the defined off-diagonal Ω sum. All six singlets and ten triplets per calculation, including higher neighbors, remain in the linked raw JSON and comparison output.

### Ph-mP

**B3LYP**

| State | E (eV) | f | h(A/L/F/M) | e(A/L/F/M) | CT |
|---|---:|---:|---|---|---:|
| S1 | 3.5496 | 0.89256 | 0.040/0.121/0.833/0.007 | 0.211/0.385/0.353/0.051 | 0.633 |
| S2 | 3.7002 | 0.00766 | 0.026/0.114/0.855/0.004 | 0.005/0.025/0.587/0.383 | 0.479 |
| S3 | 3.8680 | 0.07428 | 0.029/0.124/0.843/0.004 | 0.053/0.099/0.320/0.527 | 0.699 |
| S4 | 3.9541 | 0.01120 | 0.033/0.138/0.824/0.005 | 0.012/0.054/0.177/0.757 | 0.836 |
| S5 | 4.0861 | 0.02089 | 0.027/0.096/0.871/0.006 | 0.089/0.164/0.594/0.153 | 0.495 |
| S6 | 4.2452 | 0.06535 | 0.013/0.050/0.929/0.008 | 0.134/0.255/0.535/0.075 | 0.509 |
| T1 | 2.8070 | — | 0.069/0.237/0.691/0.003 | 0.116/0.346/0.521/0.017 | 0.402 |
| T2 | 3.2101 | — | 0.094/0.172/0.731/0.003 | 0.110/0.170/0.711/0.009 | 0.184 |
| T3 | 3.3344 | — | 0.020/0.075/0.903/0.002 | 0.010/0.012/0.949/0.029 | 0.113 |
| T4 | 3.5180 | — | 0.110/0.087/0.799/0.004 | 0.111/0.126/0.740/0.023 | 0.159 |
| T5 | 3.6881 | — | 0.197/0.100/0.698/0.004 | 0.189/0.172/0.561/0.078 | 0.302 |
| T6 | 3.7646 | — | 0.050/0.157/0.719/0.074 | 0.022/0.122/0.109/0.747 | 0.785 |
| T7 | 3.8340 | — | 0.008/0.008/0.956/0.028 | 0.057/0.155/0.731/0.056 | 0.257 |
| T8 | 3.9201 | — | 0.035/0.125/0.489/0.350 | 0.015/0.089/0.070/0.827 | 0.571 |
| T9 | 3.9970 | — | 0.014/0.059/0.431/0.496 | 0.002/0.009/0.072/0.916 | 0.471 |
| T10 | 4.0599 | — | 0.157/0.087/0.751/0.004 | 0.201/0.174/0.609/0.016 | 0.257 |
**CAM-B3LYP**

| State | E (eV) | f | h(A/L/F/M) | e(A/L/F/M) | CT |
|---|---:|---:|---|---|---:|
| S1 | 4.0871 | 0.82715 | 0.038/0.129/0.829/0.005 | 0.064/0.210/0.719/0.007 | 0.276 |
| S2 | 4.2824 | 0.40521 | 0.032/0.108/0.856/0.004 | 0.048/0.134/0.777/0.041 | 0.227 |
| S3 | 4.6396 | 0.24122 | 0.036/0.100/0.858/0.007 | 0.063/0.138/0.776/0.024 | 0.213 |
| S4 | 4.8190 | 0.07923 | 0.046/0.337/0.604/0.013 | 0.035/0.320/0.076/0.569 | 0.732 |
| S5 | 4.9768 | 0.02438 | 0.069/0.484/0.439/0.007 | 0.072/0.457/0.088/0.383 | 0.582 |
| S6 | 5.0951 | 0.11657 | 0.061/0.193/0.717/0.028 | 0.048/0.108/0.195/0.649 | 0.716 |
| T1 | 3.0110 | — | 0.058/0.225/0.715/0.002 | 0.067/0.259/0.663/0.011 | 0.226 |
| T2 | 3.3224 | — | 0.154/0.288/0.556/0.002 | 0.159/0.292/0.547/0.002 | 0.178 |
| T3 | 3.6741 | — | 0.055/0.047/0.896/0.002 | 0.052/0.030/0.915/0.003 | 0.057 |
| T4 | 3.7083 | — | 0.121/0.054/0.824/0.002 | 0.117/0.063/0.810/0.010 | 0.083 |
| T5 | 3.9228 | — | 0.113/0.026/0.621/0.241 | 0.111/0.039/0.603/0.248 | 0.081 |
| T6 | 3.9299 | — | 0.038/0.015/0.239/0.707 | 0.037/0.015/0.228/0.720 | 0.076 |
| T7 | 4.1158 | — | 0.424/0.197/0.377/0.002 | 0.420/0.202/0.376/0.002 | 0.073 |
| T8 | 4.2160 | — | 0.000/0.003/0.989/0.007 | 0.004/0.030/0.956/0.010 | 0.051 |
| T9 | 4.3694 | — | 0.090/0.789/0.115/0.006 | 0.100/0.812/0.063/0.025 | 0.296 |
| T10 | 4.4586 | — | 0.037/0.348/0.610/0.005 | 0.048/0.381/0.555/0.016 | 0.088 |


### Na-mP

**B3LYP**

| State | E (eV) | f | h(A/L/F/M) | e(A/L/F/M) | CT |
|---|---:|---:|---|---|---:|
| S1 | 3.5255 | 0.59832 | 0.058/0.141/0.795/0.006 | 0.542/0.251/0.194/0.013 | 0.767 |
| S2 | 3.7433 | 0.00546 | 0.019/0.090/0.888/0.004 | 0.038/0.016/0.810/0.136 | 0.269 |
| S3 | 3.8404 | 0.02719 | 0.040/0.131/0.824/0.005 | 0.091/0.029/0.140/0.740 | 0.877 |
| S4 | 3.9069 | 0.08393 | 0.053/0.128/0.814/0.006 | 0.145/0.076/0.118/0.661 | 0.886 |
| S5 | 4.0209 | 0.23993 | 0.184/0.107/0.704/0.004 | 0.158/0.189/0.435/0.219 | 0.621 |
| S6 | 4.1564 | 0.07332 | 0.551/0.053/0.393/0.003 | 0.234/0.306/0.436/0.024 | 0.529 |
| T1 | 2.8320 | — | 0.576/0.141/0.281/0.002 | 0.609/0.176/0.208/0.006 | 0.249 |
| T2 | 2.9558 | — | 0.344/0.075/0.579/0.002 | 0.352/0.121/0.513/0.014 | 0.172 |
| T3 | 3.2945 | — | 0.047/0.121/0.827/0.004 | 0.088/0.159/0.748/0.005 | 0.191 |
| T4 | 3.3612 | — | 0.021/0.084/0.892/0.002 | 0.035/0.057/0.883/0.026 | 0.135 |
| T5 | 3.5759 | — | 0.026/0.076/0.893/0.006 | 0.065/0.079/0.821/0.035 | 0.149 |
| T6 | 3.7830 | — | 0.074/0.186/0.726/0.013 | 0.601/0.170/0.111/0.118 | 0.831 |
| T7 | 3.8079 | — | 0.040/0.120/0.699/0.141 | 0.097/0.031/0.138/0.734 | 0.717 |
| T8 | 3.8389 | — | 0.162/0.194/0.616/0.028 | 0.107/0.253/0.465/0.175 | 0.354 |
| T9 | 3.8743 | — | 0.057/0.051/0.876/0.016 | 0.081/0.159/0.717/0.043 | 0.238 |
| T10 | 3.9157 | — | 0.523/0.115/0.344/0.018 | 0.555/0.115/0.065/0.265 | 0.407 |
**CAM-B3LYP**

| State | E (eV) | f | h(A/L/F/M) | e(A/L/F/M) | CT |
|---|---:|---:|---|---|---:|
| S1 | 4.1290 | 0.60154 | 0.045/0.093/0.858/0.004 | 0.061/0.141/0.794/0.004 | 0.198 |
| S2 | 4.3152 | 0.53113 | 0.095/0.118/0.783/0.004 | 0.117/0.155/0.696/0.032 | 0.251 |
| S3 | 4.6017 | 0.19259 | 0.438/0.082/0.477/0.003 | 0.454/0.077/0.454/0.015 | 0.164 |
| S4 | 4.6133 | 0.05713 | 0.814/0.047/0.137/0.001 | 0.832/0.040/0.125/0.004 | 0.092 |
| S5 | 4.8247 | 0.00938 | 0.375/0.106/0.511/0.008 | 0.376/0.200/0.288/0.137 | 0.343 |
| S6 | 4.9050 | 0.03123 | 0.092/0.190/0.709/0.009 | 0.081/0.163/0.087/0.669 | 0.776 |
| T1 | 2.9395 | — | 0.879/0.074/0.046/0.000 | 0.882/0.075/0.042/0.001 | 0.097 |
| T2 | 3.0888 | — | 0.067/0.084/0.847/0.002 | 0.069/0.101/0.819/0.011 | 0.114 |
| T3 | 3.4760 | — | 0.055/0.303/0.638/0.004 | 0.061/0.346/0.590/0.003 | 0.184 |
| T4 | 3.6906 | — | 0.004/0.034/0.961/0.001 | 0.002/0.010/0.982/0.006 | 0.037 |
| T5 | 3.8001 | — | 0.046/0.200/0.749/0.005 | 0.044/0.196/0.751/0.009 | 0.081 |
| T6 | 3.9355 | — | 0.001/0.012/0.046/0.941 | 0.001/0.005/0.035/0.959 | 0.078 |
| T7 | 3.9917 | — | 0.055/0.113/0.825/0.006 | 0.052/0.118/0.823/0.007 | 0.056 |
| T8 | 4.0989 | — | 0.956/0.031/0.013/0.000 | 0.959/0.029/0.012/0.000 | 0.049 |
| T9 | 4.2233 | — | 0.001/0.003/0.990/0.006 | 0.003/0.024/0.963/0.010 | 0.043 |
| T10 | 4.2859 | — | 0.847/0.067/0.085/0.000 | 0.824/0.094/0.081/0.001 | 0.091 |


### An-mP

**B3LYP**

| State | E (eV) | f | h(A/L/F/M) | e(A/L/F/M) | CT |
|---|---:|---:|---|---|---:|
| S1 | 3.1263 | 0.13500 | 0.102/0.150/0.743/0.005 | 0.942/0.043/0.013/0.001 | 0.887 |
| S2 | 3.3726 | 0.23529 | 0.840/0.031/0.129/0.001 | 0.890/0.072/0.034/0.004 | 0.236 |
| S3 | 3.6903 | 0.08249 | 0.783/0.055/0.160/0.002 | 0.139/0.382/0.357/0.123 | 0.783 |
| S4 | 3.7378 | 0.02896 | 0.035/0.079/0.881/0.005 | 0.022/0.025/0.730/0.224 | 0.337 |
| S5 | 3.8051 | 0.12464 | 0.234/0.066/0.696/0.004 | 0.070/0.233/0.322/0.374 | 0.718 |
| S6 | 3.8262 | 0.00918 | 0.921/0.023/0.055/0.001 | 0.906/0.054/0.017/0.024 | 0.117 |
| T1 | 2.0114 | — | 0.971/0.026/0.003/0.000 | 0.976/0.022/0.002/0.000 | 0.050 |
| T2 | 2.9440 | — | 0.015/0.131/0.850/0.003 | 0.110/0.199/0.667/0.024 | 0.326 |
| T3 | 3.1593 | — | 0.014/0.126/0.855/0.005 | 0.767/0.024/0.205/0.004 | 0.784 |
| T4 | 3.3418 | — | 0.017/0.078/0.901/0.004 | 0.042/0.059/0.889/0.010 | 0.144 |
| T5 | 3.4009 | — | 0.056/0.136/0.804/0.003 | 0.078/0.196/0.688/0.037 | 0.269 |
| T6 | 3.4436 | — | 0.986/0.012/0.002/0.000 | 0.976/0.022/0.001/0.001 | 0.034 |
| T7 | 3.4993 | — | 0.982/0.016/0.002/0.000 | 0.980/0.019/0.001/0.000 | 0.036 |
| T8 | 3.5856 | — | 0.268/0.104/0.624/0.004 | 0.046/0.251/0.675/0.027 | 0.323 |
| T9 | 3.6664 | — | 0.969/0.022/0.009/0.000 | 0.951/0.041/0.003/0.004 | 0.065 |
| T10 | 3.6812 | — | 0.542/0.036/0.418/0.003 | 0.068/0.336/0.542/0.054 | 0.606 |
**CAM-B3LYP**

| State | E (eV) | f | h(A/L/F/M) | e(A/L/F/M) | CT |
|---|---:|---:|---|---|---:|
| S1 | 3.7123 | 0.44734 | 0.914/0.055/0.031/0.001 | 0.931/0.047/0.021/0.001 | 0.092 |
| S2 | 4.0627 | 0.00003 | 0.985/0.014/0.001/0.000 | 0.982/0.017/0.001/0.000 | 0.031 |
| S3 | 4.1764 | 0.16877 | 0.022/0.044/0.931/0.004 | 0.028/0.057/0.912/0.003 | 0.097 |
| S4 | 4.3844 | 0.33631 | 0.055/0.102/0.839/0.005 | 0.109/0.151/0.686/0.054 | 0.292 |
| S5 | 4.6034 | 0.01382 | 0.046/0.241/0.707/0.006 | 0.711/0.041/0.243/0.005 | 0.718 |
| S6 | 4.7280 | 0.11116 | 0.633/0.088/0.275/0.004 | 0.133/0.497/0.336/0.033 | 0.687 |
| T1 | 2.0822 | — | 0.977/0.022/0.001/0.000 | 0.980/0.019/0.001/0.000 | 0.041 |
| T2 | 3.1049 | — | 0.005/0.079/0.915/0.002 | 0.006/0.094/0.888/0.013 | 0.106 |
| T3 | 3.4915 | — | 0.993/0.006/0.000/0.000 | 0.992/0.007/0.000/0.000 | 0.013 |
| T4 | 3.5198 | — | 0.025/0.309/0.661/0.004 | 0.028/0.360/0.608/0.004 | 0.187 |
| T5 | 3.6755 | — | 0.990/0.010/0.000/0.000 | 0.985/0.015/0.001/0.000 | 0.024 |
| T6 | 3.6970 | — | 0.002/0.031/0.965/0.001 | 0.001/0.010/0.982/0.007 | 0.035 |
| T7 | 3.8164 | — | 0.029/0.244/0.721/0.006 | 0.025/0.243/0.721/0.010 | 0.089 |
| T8 | 3.8702 | — | 0.983/0.016/0.001/0.000 | 0.983/0.016/0.001/0.000 | 0.031 |
| T9 | 3.9280 | — | 0.001/0.010/0.048/0.941 | 0.000/0.005/0.036/0.958 | 0.079 |
| T10 | 3.9996 | — | 0.033/0.142/0.820/0.004 | 0.025/0.148/0.822/0.005 | 0.057 |


### Py-mP

**B3LYP**

| State | E (eV) | f | h(A/L/F/M) | e(A/L/F/M) | CT |
|---|---:|---:|---|---|---:|
| S1 | 3.1687 | 0.49858 | 0.100/0.159/0.736/0.005 | 0.813/0.127/0.056/0.003 | 0.856 |
| S2 | 3.5567 | 0.50508 | 0.730/0.068/0.200/0.002 | 0.521/0.258/0.189/0.032 | 0.572 |
| S3 | 3.6813 | 0.04954 | 0.888/0.045/0.066/0.001 | 0.943/0.042/0.014/0.002 | 0.153 |
| S4 | 3.7005 | 0.02061 | 0.055/0.104/0.837/0.004 | 0.018/0.027/0.608/0.348 | 0.469 |
| S5 | 3.7778 | 0.07728 | 0.176/0.094/0.726/0.005 | 0.184/0.100/0.322/0.394 | 0.568 |
| S6 | 3.8835 | 0.02870 | 0.034/0.020/0.939/0.007 | 0.675/0.134/0.150/0.042 | 0.843 |
| T1 | 2.2837 | — | 0.939/0.046/0.015/0.000 | 0.942/0.048/0.009/0.000 | 0.099 |
| T2 | 2.8601 | — | 0.052/0.173/0.771/0.003 | 0.169/0.270/0.544/0.017 | 0.402 |
| T3 | 3.1956 | — | 0.067/0.113/0.816/0.004 | 0.374/0.072/0.547/0.008 | 0.390 |
| T4 | 3.3395 | — | 0.026/0.067/0.905/0.003 | 0.052/0.004/0.922/0.022 | 0.137 |
| T5 | 3.3699 | — | 0.825/0.060/0.114/0.001 | 0.911/0.067/0.020/0.002 | 0.225 |
| T6 | 3.4324 | — | 0.210/0.124/0.662/0.003 | 0.409/0.133/0.429/0.028 | 0.393 |
| T7 | 3.5512 | — | 0.813/0.021/0.164/0.001 | 0.837/0.043/0.116/0.004 | 0.125 |
| T8 | 3.5686 | — | 0.310/0.117/0.569/0.003 | 0.301/0.174/0.511/0.014 | 0.229 |
| T9 | 3.6425 | — | 0.803/0.034/0.162/0.001 | 0.823/0.047/0.123/0.007 | 0.097 |
| T10 | 3.7310 | — | 0.396/0.111/0.477/0.016 | 0.228/0.215/0.305/0.251 | 0.527 |
**CAM-B3LYP**

| State | E (eV) | f | h(A/L/F/M) | e(A/L/F/M) | CT |
|---|---:|---:|---|---|---:|
| S1 | 3.8741 | 1.23782 | 0.646/0.143/0.208/0.003 | 0.686/0.170/0.139/0.004 | 0.286 |
| S2 | 3.9574 | 0.03730 | 0.969/0.023/0.008/0.000 | 0.962/0.030/0.008/0.000 | 0.056 |
| S3 | 4.1744 | 0.08289 | 0.131/0.037/0.829/0.003 | 0.131/0.042/0.823/0.004 | 0.083 |
| S4 | 4.3625 | 0.33962 | 0.178/0.079/0.739/0.004 | 0.217/0.132/0.610/0.041 | 0.236 |
| S5 | 4.6337 | 0.10575 | 0.083/0.110/0.801/0.005 | 0.335/0.101/0.551/0.013 | 0.384 |
| S6 | 4.7245 | 0.03362 | 0.704/0.126/0.167/0.003 | 0.662/0.190/0.087/0.061 | 0.339 |
| T1 | 2.3805 | — | 0.966/0.031/0.004/0.000 | 0.964/0.032/0.004/0.000 | 0.058 |
| T2 | 3.0655 | — | 0.018/0.130/0.851/0.002 | 0.023/0.156/0.810/0.012 | 0.155 |
| T3 | 3.4288 | — | 0.102/0.305/0.590/0.003 | 0.112/0.338/0.548/0.002 | 0.195 |
| T4 | 3.6254 | — | 0.870/0.026/0.103/0.000 | 0.876/0.026/0.098/0.001 | 0.053 |
| T5 | 3.6918 | — | 0.018/0.033/0.948/0.001 | 0.016/0.008/0.970/0.006 | 0.039 |
| T6 | 3.7390 | — | 0.960/0.014/0.026/0.000 | 0.958/0.017/0.025/0.000 | 0.026 |
| T7 | 3.7732 | — | 0.615/0.078/0.304/0.002 | 0.625/0.069/0.302/0.003 | 0.064 |
| T8 | 3.8038 | — | 0.509/0.103/0.385/0.002 | 0.496/0.112/0.388/0.004 | 0.061 |
| T9 | 3.9272 | — | 0.003/0.011/0.047/0.940 | 0.003/0.005/0.035/0.957 | 0.078 |
| T10 | 3.9597 | — | 0.377/0.035/0.581/0.007 | 0.366/0.051/0.575/0.008 | 0.065 |

## Electronic pathway accounts

**Ph-mP.** B3LYP S1 (3.5496 eV) redistributes a framework-centered hole toward linker/appendage while retaining framework electron density: a mixed local/CT excitation. T1 (2.8070 eV) is more local on framework/linker. T4 (3.5180 eV), between T3=3.3344 and T5=3.6881 eV, is predominantly framework-local (hF=0.799,eF=0.740); its proximity and character difference make T4↔S1 an electronic candidate. CAM-B3LYP S1 (4.0871 eV) is much more framework-local; the corresponding B3LYP T4 character remains CAM T4 at 3.7083 eV (squared density overlap 0.765), so its original near-resonance is not robust. CAM T7 at 4.1158 eV is instead close to S1 and spreads local excitation over appendage/linker/framework; T6=3.9299 and T8=4.2160 eV establish its placement. This supports alternative upper-triplet connections but no uniquely established T4 route.

**Na-mP.** B3LYP S1 (3.5255 eV) transfers substantial density from framework toward naphthyl/linker. T1/T2 (2.8320/2.9558 eV) mix local naphthyl and framework excitations. T4/T5 (3.3612/3.5759 eV) bracket S1 with framework-local character; T5 is the closest of these and T6=3.7831 eV supplies the upper neighbor and a more strongly redistributed state. These create local-triplet/CT-singlet candidates. CAM S1=4.1290 eV is predominantly framework-local, while CAM T8=4.0989 eV is naphthyl-local (hA=0.956,eA=0.959), bracketed by T7=3.9917 and T9=4.2233 eV. That spatially distinct near-level pair is another electronic possibility, but it is not the same pair as B3LYP T5/S1. B3 T5 tracks CAM T5 (overlap 0.864), whose energy is 3.8001 eV. Thus a fine Ph/Na ordering based on one near-gap is unsupported.

**An-mP.** The lowest triplet is robustly anthracene-local: B3 T1=2.0114 eV, CAM T1=2.0822 eV, with ~0.97–0.98 hole and electron populations on the appendage and intermethod overlap 0.989. B3 S1=3.1263 eV is framework→anthracene CT-like; T3=3.1593 eV has a closely related redistribution (hF=0.855,eA=0.767), between T2=2.9440 and T4=3.3418 eV. T2 and T4 are more local framework excitations, giving both similar-CT and local/CT alternatives around S1. A small same-character singlet/triplet separation is consistent with reduced exchange but does not prove SOC. CAM changes the account: the B3 S1 character tracks CAM S5=4.6034 eV (best overlap 0.534), whereas B3 S2 tracks CAM S1=3.7123 eV (0.755). CAM S1 is anthracene-local. CAM T5=3.6755 eV is also anthracene-local and T6=3.6970 eV framework-local, bounded by T4=3.5198 and T7=3.8164 eV. The framework-local T6/anthracene-local S1 pair supplies a distinct-character candidate; T5/S1 is a same-region alternative. The B3 near-CT pair cannot be presented as a method-independent route to physical S1.

**Py-mP.** T1 remains pyrene-local (B3 2.2837 eV, CAM 2.3805 eV; intermethod overlap 0.977). B3 S1=3.1687 eV is framework→pyrene CT-like (hF=0.736,eA=0.813); T3=3.1956 eV is a mixed framework/pyrene excitation (hF=0.816,eF=0.547,eA=0.374), between T2=2.8601 and T4=3.3395 eV. This is an electronically plausible upper-triplet/S1 connection with differing local/CT admixture. CAM S1=3.8741 eV is predominantly pyrene-local with framework/linker mixing, and S2=3.9574 eV is still more purely pyrene-local. Nearby CAM T7/T8=3.7732/3.8038 eV mix appendage/framework local excitations; T9=3.9272 eV is methylphenyl-local, and T10=3.9598 eV mixes framework/appendage. These neighbors establish multiple spatial alternatives, including a distinct-region T9/S1 pair whose coupling is wholly untested. B3 T3 best matches CAM T3=3.4288 eV (overlap 0.516), not whichever CAM root happens to lie closest to S1.

In each account, the spin change requires a coupling mechanism beyond these spin-free calculations. A possible higher-triplet→higher-singlet step followed by singlet internal conversion can also connect to S1 when state ordering places the physically corresponding singlet above S1, as demonstrated by An. Neither internal-conversion connectivity nor branching is calculated. Local/CT diversity is useful electronic evidence for considering spin-vibronic mechanisms, not a calculation of that mechanism. Purely π-electron local/CT differences do not by themselves establish an El-Sayed-allowed transition or a large SOC.

## What aromatic substitution changes

At both functionals An/Py have much lower, appendage-local T1 states than Ph/Na. Their added fused π systems therefore supply a low local triplet reservoir and additional local singlets/triplets that compete with framework and charge-transfer excitations. This is the structural explanation, beyond repeating individual root labels. B3LYP shows increasing appendage electron participation in S1 from Ph through Na to An/Py, while the hole stays mainly on the shared framework. CAM instead places framework-local S1 in Ph/Na and appendage-local or mixed S1 in An/Py. Together these results support a change in local/CT competition and state density with substitution, while showing that a universal CT-S1 assignment is unreliable.

No ranking of RISC efficiency, kinetic dominance, oscillator-strength-derived yield, or monotonically increasing CT content is established. Ph/Na S1 ordering even reverses across the two functionals. Anthracene versus pyrene is not a simple ring-count rule: topology, local excitation energies, attachment and torsion matter. The common qualitative grouping is more secure than a fine four-member ranking.

## Character tracking, checks and limitations

For states at identical geometry/basis, squared Frobenius inner products of normalized D matrices quantify spatial-excitation similarity. They are neither SOC nor transition rates. Geometry checks use the same AO labels at different geometries, so those overlaps are only AO-coordinate descriptors; fragment populations support their interpretation. Pilot→DFT-geometry S1 overlaps are Ph 0.909, Na 0.946, An 0.984 and Py 0.987. Intermethod S1 overlaps are Ph 0.725, Na 0.433, An best to S5 0.534, and Py 0.433; weak matches are not treated as unique correspondence. Physical An local singlets and triplets reorder explicitly. The complete overlap matrices, not only best matches, are retained.

These are single-excitation TDA results in def2-SVP, without diffuse/basis convergence or a higher-level gas-phase calibration. Charge-transfer energies are particularly functional sensitive. The partition is basis-dependent and no exact percentage threshold defines local, CT or hybrid character. The references are locally force-converged S0 geometries, not Hessian-certified global minima. No relaxed S1/T1 energies, thermal free energies, solvent shifts, SOC, vibronic coupling, crossing search, trajectories, ISC/RISC rates, experimental yields or device properties were computed. The bounded state window establishes the neighborhoods used here; it is not a complete spectrum.

All successful calculations are retained. No quantum calculation failed or was replaced after interruption; original submission keys/job IDs were reconciled. The universal CT-S1 hypothesis was rejected after functional checks. Early screening near-resonance assignments were revised and remain labeled by method/geometry.

## Reproducibility and evidence files

The artifact catalog in results.json gives SHA256 values and original paths for identities, optimized geometries, raw state JSON, PySCF logs, response arrays, managed submission requests, and authored programs. The principal derived comparison is `outputs/execution_jobs/job_046833bebe8a4139ab8bd53a58616e77/outputs/state_comparison.json`; its readable overlap summary is in the same directory. `code/compare_states.py` reproduces the analysis from the manifest and declared inputs. `code/vertical_states.py` stores converged energies, f values, Ω matrices, NTO descriptors and complete X/D arrays. `code/refine_s0.py` and its native step logs reproduce the reference optimization.

- comparison: `outputs/execution_jobs/job_046833bebe8a4139ab8bd53a58616e77/outputs/state_comparison.json`
- Ph_geometry: `outputs/execution_jobs/job_592e437d558b4de78f9764d6630a7718/outputs/Ph_dft_geometry.json`
- Ph_b: `outputs/execution_jobs/job_19149095c9db4bcb98c5f2196cf9717f/outputs/Ph_b3lyp_final_states.json`
- Ph_cam: `outputs/execution_jobs/job_b56d61f579634aa98dfff99ea9071e73/outputs/Ph_cam-b3lyp_final_states.json`
- Na_geometry: `outputs/execution_jobs/job_56c478d1449f4501a3ee9083b04dcf9e/outputs/Na_dft_geometry.json`
- Na_b: `outputs/execution_jobs/job_01ac285c233a43a78deeaad5a5c9169b/outputs/Na_b3lyp_final_states.json`
- Na_cam: `outputs/execution_jobs/job_f984e218db8643ba99517da806e2c9e5/outputs/Na_cam-b3lyp_final_states.json`
- An_geometry: `outputs/execution_jobs/job_9dd6d28004634ed98397cceac34a28c3/outputs/An_dft_geometry.json`
- An_b: `outputs/execution_jobs/job_02493152cf91460b869d649f37ad1e3c/outputs/An_b3lyp_dftgeom_states.json`
- An_cam: `outputs/execution_jobs/job_802a63b6dd64460c85fef89b244d9c20/outputs/An_cam-b3lyp_final_states.json`
- Py_geometry: `outputs/execution_jobs/job_f2b07ad976c948b9b75c489b7049177f/outputs/Py_dft_geometry.json`
- Py_b: `outputs/execution_jobs/job_9ad31cb527bf4da1a6d94d58859e69bf/outputs/Py_b3lyp_dftgeom_states.json`
- Py_cam: `outputs/execution_jobs/job_b0a6bcbea6e142cdb17f1b93aeca3917/outputs/Py_cam-b3lyp_final_states.json`
