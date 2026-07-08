import qiskit as qk
from qiskit.ignis.mitigation import complete_meas_cal

qreg = qk.QuantumRegister(7)

# Use unique physical qubits for each logical qubit
layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13,
    qreg[3]: 17,
    qreg[4]: 14,
    qreg[5]: 15,   # changed from 12 to a free physical qubit
    qreg[6]: 6
}

meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2], qr=qreg, circlabel='mcal'
)

print(meas_calibs[0])

# Transpile with the valid initial layout
transpiled_calibs = qk.compiler.transpile(meas_calibs, initial_layout=layout)

# Execute the transpiled circuits without passing initial_layout again
# job = qk.execute(transpiled_calibs, backend=backend)
