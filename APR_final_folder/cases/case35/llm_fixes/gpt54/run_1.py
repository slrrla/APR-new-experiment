import qiskit as qk
from qiskit.ignis.mitigation import complete_meas_cal

qreg = qk.QuantumRegister(7)

# Valid one-to-one layout
layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13,
    qreg[3]: 17,
    qreg[4]: 14,
    qreg[5]: 15,
    qreg[6]: 6
}

########## error mitigation ##########

meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2],
    qr=qreg,
    circlabel='mcal'
)

print(meas_calibs[0])

# If you need a fixed mapping, transpile once with a valid layout
transpiled_calibs = qk.compiler.transpile(meas_calibs, initial_layout=layout)
