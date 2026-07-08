qreg[0] -> 12
qreg[5] -> 12


import qiskit as qk

# For older Qiskit versions with Ignis
from qiskit.ignis.mitigation.measurement import complete_meas_cal

# Quantum register
qreg = qk.QuantumRegister(7, "q")

# Measurement calibration circuits only for qubits 0, 1, 2
meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2],
    qr=qreg,
    circlabel="mcal"
)

print(meas_calibs[0])

# Use a valid one-to-one layout only for the qubits actually used
# Map qreg[0], qreg[1], qreg[2] to distinct physical qubits
initial_layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13,
}

# Transpile once with initial_layout
transpiled_calibs = qk.compiler.transpile(
    meas_calibs,
    initial_layout=initial_layout
)

# If running on a backend, do NOT also pass initial_layout again to execute/run
# Example:
# backend = provider.get_backend("your_backend_name")
# job = backend.run(transpiled_calibs)
# result = job.result()


full_layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13,
    qreg[3]: 17,
    qreg[4]: 14,
    qreg[5]: 15,   # changed from 12 to unique value
    qreg[6]: 6,
}