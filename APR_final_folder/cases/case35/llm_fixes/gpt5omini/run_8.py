
import qiskit as qk
from qiskit.ignis.mitigation import complete_meas_cal

qreg = qk.QuantumRegister(7, 'q')

# Ensure each virtual qubit maps to a unique physical qubit index
# and that indices are valid for the target backend.
layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13,
    # optional: map other qubits if you need them; they must be unique
    qreg[3]: 17,
    qreg[4]: 14,
    qreg[5]: 10,   # changed to a unique physical qubit (was 12)
    qreg[6]: 6
}

meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2], qr=qreg, circlabel='mcal')

# Transpile with the initial layout (supply backend or coupling_map if required)
# Replace `backend` with your actual backend object
transpiled_calibs = qk.compiler.transpile(meas_calibs, initial_layout=layout, backend=backend)

# Then execute on backend (no need to pass initial_layout again if you already transpiled)
job = qk.execute(transpiled_calibs, backend=backend, shots=1024)
