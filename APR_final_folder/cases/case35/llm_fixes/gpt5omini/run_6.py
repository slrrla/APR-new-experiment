import qiskit as qk
from qiskit.ignis.mitigation import complete_meas_cal

qreg = qk.QuantumRegister(7)

# Fix: each virtual qubit must map to a unique physical qubit index
layout = {qreg[0]: 12,
          qreg[1]: 11,
          qreg[2]: 13,
          qreg[3]: 17,
          qreg[4]: 14,
          qreg[5]: 15,   # changed from 12 -> 15 to avoid duplicate
          qreg[6]: 6}

########## error mitigation ##########
meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2], qr=qreg, circlabel='mcal')
print(meas_calibs[0])

# Transpile and keep the result. Provide backend if you want backend-specific transpilation.
meas_calibs = qk.compiler.transpile(meas_calibs, initial_layout=layout)

# Now execute the transpiled circuits without re-specifying initial_layout
# job = qk.execute(meas_calibs, backend, shots=1024)
