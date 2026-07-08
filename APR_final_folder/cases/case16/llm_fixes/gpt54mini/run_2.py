from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit_aer import Aer

qr = QuantumRegister(5, 'qr')
cr = ClassicalRegister(5, 'cr')

# Circuit for statevector: no measurements
ghz_sv = QuantumCircuit(qr)
ghz_sv.h(qr[0])
ghz_sv.cx(qr[0], qr[1])
ghz_sv.cx(qr[1], qr[2])
ghz_sv.cx(qr[2], qr[3])
ghz_sv.cx(qr[3], qr[4])

# Circuit for measurement (if needed)
ghz_meas = ghz_sv.copy()
ghz_meas.add_register(cr)
ghz_meas.barrier()
ghz_meas.measure(qr, cr)

# Statevector simulation
sim_backend = Aer.get_backend('statevector_simulator')
tqc = transpile(ghz_sv, sim_backend)
sim_result = sim_backend.run(tqc).result()
print(sim_result.get_statevector())
