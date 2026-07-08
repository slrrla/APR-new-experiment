{
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13,
    qreg[3]: 17,
    qreg[4]: 14,
    qreg[5]: 12,   # duplicate physical qubit
    qreg[6]: 6
}


import qiskit as qk

# For older Qiskit versions where Ignis is available
from qiskit.ignis.mitigation.measurement import complete_meas_cal

# Quantum register
qreg = qk.QuantumRegister(7, "q")

# Measurement calibration circuits for qubits 0, 1, 2
meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2],
    qr=qreg,
    circlabel='mcal'
)

print(meas_calibs[0])

# Valid one-to-one layout for the qubits actually used by the calibration circuits
layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13,
}

# Transpile once with the layout
transpiled_calibs = qk.compiler.transpile(
    meas_calibs,
    initial_layout=layout
)

print(transpiled_calibs[0])

# If using a backend, do this instead:
#
# backend = provider.get_backend("your_backend_name")
# transpiled_calibs = qk.compiler.transpile(
#     meas_calibs,
#     backend=backend,
#     initial_layout=layout
# )
# job = backend.run(transpiled_calibs)


full_layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13,
    qreg[3]: 17,
    qreg[4]: 14,
    qreg[5]: 15,
    qreg[6]: 6
}