import qiskit as qk
from qiskit.ignis.mitigation.measurement import complete_meas_cal

# Create a 7-qubit register
qreg = qk.QuantumRegister(7, 'q')

# Use a valid one-to-one mapping: each virtual qubit maps to a unique physical qubit
layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13,
    qreg[3]: 17,
    qreg[4]: 14,
    qreg[5]: 15,   # changed from 12 to a unique physical qubit
    qreg[6]: 6
}

# Generate measurement calibration circuits
meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2],
    qr=qreg,
    circlabel='mcal'
)

print(meas_calibs[0])

# Transpile with a valid initial layout
transpiled_calibs = qk.compiler.transpile(meas_calibs, initial_layout=layout)

# If you need to run them, execute the transpiled circuits (no need to pass initial_layout again)
# backend = qk.Aer.get_backend('qasm_simulator')
# job = qk.execute(transpiled_calibs, backend=backend)