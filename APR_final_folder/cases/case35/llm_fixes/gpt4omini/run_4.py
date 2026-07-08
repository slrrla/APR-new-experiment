import qiskit as qk
from qiskit.ignis.mitigation import complete_meas_cal

qreg = qk.QuantumRegister(7)
layout = {qreg[0]: 12, 
          qreg[1]: 11,
          qreg[2]: 13, 
          qreg[3]: 17, 
          qreg[4]: 14, 
          qreg[5]: 12, 
          qreg[6]: 6}

########## error mitigation ##########

meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2], qr=qreg, circlabel='mcal') 
print(meas_calibs[0])

# Create a layout that corresponds to the qubits used in meas_calibs
calibration_layout = {qreg[0]: 12, qreg[1]: 11, qreg[2]: 13}

# Transpile using the correct initial_layout
transpiled_calibs = qk.compiler.transpile(meas_calibs, initial_layout=calibration_layout)

# If you plan to execute, make sure to use the transpiled version
# qk.execute(transpiled_calibs, ...)