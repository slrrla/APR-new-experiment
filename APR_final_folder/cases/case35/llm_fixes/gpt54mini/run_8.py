import qiskit as qk

# Use a valid, one-to-one initial layout
qreg = qk.QuantumRegister(7)

layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13,
    qreg[3]: 17,
    qreg[4]: 14,
    qreg[5]: 15,   # changed from 12 to a unique physical qubit
    qreg[6]: 6
}

# If you are on an older Qiskit version with Ignis available:
from qiskit.ignis.mitigation.measurement import complete_meas_cal

meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2],
    qr=qreg,
    circlabel='mcal'
)

print(meas_calibs[0])

# Transpile with the valid initial_layout
transpiled_cals = qk.compiler.transpile(meas_calibs, initial_layout=layout)

print(transpiled_cals[0])