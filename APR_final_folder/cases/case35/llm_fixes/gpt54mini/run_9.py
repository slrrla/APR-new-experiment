qreg[0]: 12,
...
qreg[5]: 12,   # duplicate physical qubit 12


import qiskit as qk
from qiskit.ignis.mitigation.measurement import complete_meas_cal

# Logical qubits used for measurement calibration
qreg = qk.QuantumRegister(7, "q")
qubit_list = [0, 1, 2]

# Use a valid one-to-one layout for the qubits actually used by the calibration circuits
# Ensure all physical qubits are distinct and within the backend's valid range
layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13,
}

meas_calibs, state_labels = complete_meas_cal(
    qubit_list=qubit_list,
    qr=qreg,
    circlabel='mcal'
)

print(meas_calibs[0])

# Transpile with a valid initial layout
transpiled_calibs = qk.compiler.transpile(
    meas_calibs,
    initial_layout=layout
)

print(transpiled_calibs[0])


# Example:
# job = qk.execute(transpiled_calibs, backend=backend)