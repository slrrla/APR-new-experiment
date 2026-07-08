import qiskit as qk
from qiskit.ignis.mitigation.measurement import complete_meas_cal

qreg = qk.QuantumRegister(7)

# Must be one-to-one: no repeated physical qubit indices
layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13,
    qreg[3]: 17,
    qreg[4]: 14,
    qreg[5]: 15,
    qreg[6]: 6
}

# Generate measurement calibration circuits
meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2], qr=qreg, circlabel='mcal'
)

print(meas_calibs[0])

# Transpile with a valid initial layout
transpiled_calibs = qk.compiler.transpile(meas_calibs, initial_layout=layout)

# Then execute the transpiled circuits, not the original ones
# job = qk.execute(transpiled_calibs, backend=backend)
