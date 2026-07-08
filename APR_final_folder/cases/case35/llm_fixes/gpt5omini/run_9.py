
import qiskit as qk
from qiskit.ignis.mitigation import complete_meas_cal
from qiskit.transpiler import Layout

qreg = qk.QuantumRegister(7)
# Only map the qubits used by the calibration circuits; ensure unique physical indices
layout = { qreg[0]: 12,
           qreg[1]: 11,
           qreg[2]: 13 }

meas_calibs, state_labels = complete_meas_cal(qubit_list=[0, 1, 2], qr=qreg, circlabel='mcal')
print(meas_calibs[0])

# either pass a dict with unique indices
transpiled_calibs = qk.compiler.transpile(meas_calibs, initial_layout=layout, backend=backend)
# then execute the transpiled circuits
job = qk.execute(transpiled_calibs, backend=backend, shots=1024)

# Or build an explicit Layout object (optionally)
layout_obj = Layout()
layout_obj[qreg[0]] = 12
layout_obj[qreg[1]] = 11
layout_obj[qreg[2]] = 13
transpiled_calibs = qk.compiler.transpile(meas_calibs, initial_layout=layout_obj, backend=backend)
job = qk.execute(transpiled_calibs, backend=backend, shots=1024)
