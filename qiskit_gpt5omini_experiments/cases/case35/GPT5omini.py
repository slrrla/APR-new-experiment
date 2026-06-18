from qiskit import compiler
from qiskit.ignis.mitigation import complete_meas_cal

# build calibration circuits on qreg
meas_calibs, state_labels = complete_meas_cal(qubit_list=[0, 1, 2], qr=qreg, circlabel='mcal')

# create a valid 1:1 initial layout for the 3 qubits used
# — each physical index must be unique and within backend.configuration().n_qubits
layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13
}

# Transpile with the valid layout. If you have a backend, pass it so transpiler validates indices:
transpiled_calibs = compiler.transpile(meas_calibs, backend=backend, initial_layout=layout)

# then execute the transpiled circuits on the backend
job = backend.run(transpiled_calibs, shots=8192)  # or qiskit.execute(transpiled_calibs, backend, ...)
