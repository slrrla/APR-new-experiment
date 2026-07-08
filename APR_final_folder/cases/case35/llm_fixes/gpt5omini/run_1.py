
import qiskit as qk
from qiskit.ignis.mitigation import complete_meas_cal

qreg = qk.QuantumRegister(7)

# Make sure each virtual qubit maps to a unique physical qubit index
layout = {qreg[0]: 12,
          qreg[1]: 11,
          qreg[2]: 13,
          qreg[3]: 17,
          qreg[4]: 14,
          qreg[5]: 15,  # changed from 12 to a unique index
          qreg[6]: 6}

meas_calibs, state_labels = complete_meas_cal(qubit_list=[0, 1, 2], qr=qreg, circlabel='mcal')
print(meas_calibs[0])

# Provide the actual backend so the transpiler can validate the layout
provider = qk.IBMQ.load_account()  # or your provider code
backend = provider.get_backend('your_backend_name')

# Transpile with the backend and a valid, injective initial_layout
transpiled_calibs = qk.compiler.transpile(meas_calibs, backend=backend, initial_layout=layout)

# Then execute using the backend (you can omit initial_layout in execute if you already transpiled)
job = qk.execute(transpiled_calibs, backend=backend, shots=1024)
