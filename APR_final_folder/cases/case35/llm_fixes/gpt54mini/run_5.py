import qiskit as qk
from qiskit.ignis.mitigation.measurement import complete_meas_cal

# Quantum register
qreg = qk.QuantumRegister(7, 'q')

# Valid one-to-one layout: each virtual qubit must map to a unique physical qubit
layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13,
    qreg[3]: 17,
    qreg[4]: 14,
    qreg[5]: 15,   # fixed: was duplicated as 12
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
transpiled_calibs = qk.compiler.transpile(
    meas_calibs,
    initial_layout=layout
)

# Then execute the transpiled circuits on your backend
# job = qk.execute(transpiled_calibs, backend=backend)
