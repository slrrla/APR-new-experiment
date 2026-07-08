import qiskit as qk
from qiskit.ignis.mitigation import complete_meas_cal

qreg = qk.QuantumRegister(7)
layout = {0: 12, 
          1: 11,
          2: 13}  # Corrected to match the logical qubit indices

########## error mitigation ##########

meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2], qr=qreg, circlabel='mcal') 
print(meas_calibs[0])

# Transpilation with corrected initial layout
transpiled_meas_calibs = qk.compiler.transpile(meas_calibs, initial_layout=layout)