layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13,
    qreg[3]: 17,
    qreg[4]: 14,
    qreg[5]: 12,   # duplicate of qreg[0]
    qreg[6]: 6
}


import qiskit as qk

# For older Qiskit versions with Ignis:
from qiskit.ignis.mitigation.measurement import complete_meas_cal

# 7-qubit logical register
qreg = qk.QuantumRegister(7, "q")

# Valid one-to-one layout for all 7 qubits
layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13,
    qreg[3]: 17,
    qreg[4]: 14,
    qreg[5]: 15,   # fixed: no duplicate physical qubit
    qreg[6]: 6
}

# Measurement calibration circuits for qubits 0,1,2
meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2],
    qr=qreg,
    circlabel='mcal'
)

print(meas_calibs[0])

# Better: use only the relevant subset layout for the calibration circuits
cal_layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13
}

# Transpile once with a valid layout
transpiled_calibs = qk.compiler.transpile(
    meas_calibs,
    initial_layout=cal_layout
)

print(transpiled_calibs[0])


# Example:
# job = backend.run(transpiled_calibs)