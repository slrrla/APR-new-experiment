
import qiskit as qk
from qiskit.ignis.mitigation import complete_meas_cal

qreg = qk.QuantumRegister(7)
# Ensure all mapped physical qubit indices are unique and valid for your backend
layout = {qreg[0]: 12,
          qreg[1]: 11,
          qreg[2]: 13,
          qreg[3]: 17,
          qreg[4]: 14,
          qreg[5]: 10,   # changed from 12 -> unique physical qubit
          qreg[6]: 6}

########## error mitigation ##########
meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2], qr=qreg, circlabel='mcal')
print(meas_calibs[0])

# If you have a backend object, pass it to transpile so the layout is validated
# backend = provider.get_backend('your_backend_name')   # obtain your backend
transpiled = qk.compiler.transpile(meas_calibs, initial_layout=layout)  # or pass backend=backend

# If you use qk.execute, pass the backend and initial_layout via transpile:
# circuits = qk.compiler.transpile(meas_calibs, backend=backend, initial_layout=layout)
# job = qk.execute(circuits, backend=backend, shots=… )
