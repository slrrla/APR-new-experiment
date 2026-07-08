import qiskit as qk
from qiskit.ignis.mitigation import complete_meas_cal

qreg = qk.QuantumRegister(7)

# Use a valid one-to-one mapping: all physical qubits must be unique
layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13,
    qreg[3]: 17,
    qreg[4]: 14,
    qreg[5]: 15,
    qreg[6]: 6
}

# Generate calibration circuits for the selected qubits
meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2],
    qr=qreg,
    circlabel='mcal'
)

# Transpile with the valid layout
transpiled_calibs = qk.compiler.transpile(meas_calibs, initial_layout=layout)

print(transpiled_calibs[0])
