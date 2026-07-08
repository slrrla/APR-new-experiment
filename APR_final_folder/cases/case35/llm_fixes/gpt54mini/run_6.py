import qiskit as qk
from qiskit.ignis.mitigation import complete_meas_cal

# Create quantum register
qreg = qk.QuantumRegister(7)

# Use a valid one-to-one layout: each logical qubit maps to a unique physical qubit
layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13,
    qreg[3]: 17,
    qreg[4]: 14,
    qreg[5]: 15,   # fixed: was 12, which duplicated qreg[0]
    qreg[6]: 6
}

# Generate measurement calibration circuits for qubits 0, 1, 2
meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2],
    qr=qreg,
    circlabel='mcal'
)

print(meas_calibs[0])

# Transpile calibration circuits with the valid initial layout
# (use an appropriate backend in real execution)
transpiled_calibs = qk.compiler.transpile(
    meas_calibs,
    initial_layout=layout
)

# If you later execute, do it on the transpiled circuits:
# job = qk.execute(transpiled_calibs, backend=backend)


layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13
}