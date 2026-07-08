
import qiskit as qk
from qiskit.ignis.mitigation import complete_meas_cal

qreg = qk.QuantumRegister(7)

# FIX: each virtual qubit must map to a unique physical qubit index
layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13,
    qreg[3]: 17,
    qreg[4]: 14,
    qreg[5]: 10,   # changed from 12 to a unique index
    qreg[6]: 6
}

meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2], qr=qreg, circlabel='mcal')
print(meas_calibs[0])

# Provide a backend when transpiling so layout is checked/used correctly.
# Example: backend = provider.get_backend('your_backend_name')
# Transpile with the validated initial layout:
transpiled_calibs = qk.compiler.transpile(meas_calibs, backend=backend, initial_layout=layout)

# Then execute the transpiled circuits
job = qk.execute(transpiled_calibs, backend=backend)
