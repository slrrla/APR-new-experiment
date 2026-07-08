from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, execute
from qiskit import BasicAer

qr = QuantumRegister(5, 'qr')
cr = ClassicalRegister(5, 'cr')

# Circuit for statevector simulation: no measurements
ghz_sv = QuantumCircuit(qr)

ghz_sv.h(qr[0])
ghz_sv.cx(qr[0], qr[1])
ghz_sv.cx(qr[1], qr[2])
ghz_sv.cx(qr[2], qr[3])
ghz_sv.cx(qr[3], qr[4])

ghz_sv.draw()

sim_backend = BasicAer.get_backend('statevector_simulator')
sim_result = execute(ghz_sv, sim_backend).result()
print(sim_result.get_statevector(ghz_sv))
