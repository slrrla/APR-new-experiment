import qiskit as qk

# If using older Qiskit with Ignis available:
from qiskit.ignis.mitigation.measurement import complete_meas_cal

# Quantum register
qreg = qk.QuantumRegister(7, name="q")

# Use a valid, unique initial layout
layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13,
    qreg[3]: 17,
    qreg[4]: 14,
    qreg[5]: 15,   # fixed: was duplicated as 12
    qreg[6]: 6
}

# Build measurement calibration circuits for the first 3 qubits
meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[qreg[0], qreg[1], qreg[2]],
    qr=qreg,
    circlabel="mcal"
)

print(meas_calibs[0])

# Transpile with the valid layout
transpiled_calibs = qk.compiler.transpile(
    meas_calibs,
    initial_layout=layout
)

print(transpiled_calibs[0])