
import qiskit as qk
from qiskit.ignis.mitigation import complete_meas_cal

qreg = qk.QuantumRegister(7)
# Ensure all physical qubit indices are unique
layout = {qreg[0]: 12,
          qreg[1]: 11,
          qreg[2]: 13,
          qreg[3]: 17,
          qreg[4]: 14,
          qreg[5]: 16,   # was 12 (duplicate) — changed to a unique index
          qreg[6]: 6}

########## error mitigation ##########
meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2], qr=qreg, circlabel='mcal')
print(meas_calibs[0])

# Transpile with the corrected unique layout
transpiled = qk.compiler.transpile(meas_calibs, initial_layout=layout)
# Optionally, pass the same initial_layout to execute (not required if you already transpiled)
# job = qk.execute(transpiled, backend, shots=1024)
