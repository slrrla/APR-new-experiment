from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit import Aer, transpile

qr = QuantumRegister(5, 'qr')
cr = ClassicalRegister(5, 'cr')

# Circuit for statevector inspection: no measurements
ghz_sv = QuantumCircuit(qr)
ghz_sv.h(qr[0])
ghz_sv.cx(qr[0], qr[1])
ghz_sv.cx(qr[1], qr[2])
ghz_sv.cx(qr[2], qr[3])
ghz_sv.cx(qr[3], qr[4])

sv_backend = Aer.get_backend('statevector_simulator')
sv_job = sv_backend.run(transpile(ghz_sv, sv_backend))
sv_result = sv_job.result()
print(sv_result.get_statevector())

# Separate circuit for measurement/counts
ghz_meas = QuantumCircuit(qr, cr)
ghz_meas.h(qr[0])
ghz_meas.cx(qr[0], qr[1])
ghz_meas.cx(qr[1], qr[2])
ghz_meas.cx(qr[2], qr[3])
ghz_meas.cx(qr[3], qr[4])
ghz_meas.barrier(qr)
ghz_meas.measure(qr, cr)

qasm_backend = Aer.get_backend('qasm_simulator')
qasm_job = qasm_backend.run(transpile(ghz_meas, qasm_backend), shots=1024)
qasm_result = qasm_job.result()
print(qasm_result.get_counts())
