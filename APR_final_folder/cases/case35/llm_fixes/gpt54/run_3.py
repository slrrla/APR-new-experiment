import qiskit as qk
from qiskit.ignis.mitigation.measurement import complete_meas_cal

qreg = qk.QuantumRegister(7)

# Valid one-to-one layout for only the qubits used by the calibration circuits
layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13
}

########## error mitigation ##########

meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2],
    qr=qreg,
    circlabel='mcal'
)

print(meas_calibs[0])

transpiled_calibs = qk.compiler.transpile(
    meas_calibs,
    initial_layout=layout
)
