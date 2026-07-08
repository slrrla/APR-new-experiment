import qiskit as qk
from qiskit.ignis.mitigation.measurement import complete_meas_cal

# Define a 7-qubit logical register
qreg = qk.QuantumRegister(7, "q")

# Measurement calibration is only for logical qubits 0, 1, 2
meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2],
    qr=qreg,
    circlabel="mcal"
)

print(meas_calibs[0])

# Use a valid, unique layout only for the qubits involved in these circuits.
# Since the calibration circuits use qreg[0], qreg[1], qreg[2], map only those.
layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13,
}

# Transpile once with the layout
transpiled_meas_calibs = qk.compiler.transpile(
    meas_calibs,
    initial_layout=layout
)

# If executing on a backend, do NOT pass initial_layout again to execute/run.
# Example:
# backend = qk.Aer.get_backend("qasm_simulator")
# job = backend.run(transpiled_meas_calibs, shots=1024)
# result = job.result()


full_layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13,
    qreg[3]: 17,
    qreg[4]: 14,
    qreg[5]: 15,  # changed from 12 to a unique physical qubit
    qreg[6]: 6,
}