
import qiskit as qk
from qiskit.ignis.mitigation import complete_meas_cal

qreg = qk.QuantumRegister(7)

# Make sure each virtual qubit maps to a unique physical qubit index
layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13,
    qreg[3]: 17,
    qreg[4]: 14,
    qreg[5]: 15,  # changed so it's unique
    qreg[6]: 6
}

########## error mitigation ##########
meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2], qr=qreg, circlabel='mcal')
print(meas_calibs[0])

# Transpile with the unique initial_layout, capture returned circuits
transpiled_calibs = qk.compiler.transpile(meas_calibs, initial_layout=layout)

# Then execute the transpiled circuits on the backend (no need to pass initial_layout again)
# backend = qk.get_backend(...)  # set your backend here
# job = qk.execute(transpiled_calibs, backend, shots=1024)
