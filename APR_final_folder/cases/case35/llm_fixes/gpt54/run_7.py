qreg[0] -> 12
qreg[5] -> 12   # duplicate physical target


{qreg[0]: 12, qreg[1]: 11, qreg[2]: 13}


import qiskit as qk

# For older Qiskit versions with Ignis:
from qiskit.ignis.mitigation.measurement import complete_meas_cal

# Quantum register
qreg = qk.QuantumRegister(7, "q")

# Only map the qubits actually used by the measurement calibration circuits
layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13,
}

########## error mitigation ##########

# Generate calibration circuits for qubits 0, 1, 2
meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2],
    qr=qreg,
    circlabel='mcal'
)

print(meas_calibs[0])

# Transpile with a valid, one-to-one initial layout
transpiled_calibs = qk.compiler.transpile(
    meas_calibs,
    initial_layout=layout
)

print(transpiled_calibs[0])

# If executing later, execute the transpiled circuits directly
# Example:
# backend = provider.get_backend("...")
# job = backend.run(transpiled_calibs)


full_layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13,
    qreg[3]: 17,
    qreg[4]: 14,
    qreg[5]: 15,   # changed from 12 to unique value
    qreg[6]: 6,
}


  from qiskit.ignis.mitigation.measurement import complete_meas_cal