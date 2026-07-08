import qiskit as qk
from qiskit.ignis.mitigation.measurement import complete_meas_cal

qreg = qk.QuantumRegister(7)

# Use a valid one-to-one mapping only for the qubits involved in calibration
layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13
}

meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2],
    qr=qreg,
    circlabel='mcal'
)

print(meas_calibs[0])

# Transpile once with the layout
transpiled_calibs = qk.compiler.transpile(
    meas_calibs,
    initial_layout=layout
)

# Then run transpiled_calibs on the backend without passing initial_layout again
