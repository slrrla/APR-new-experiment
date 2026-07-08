
from qiskit import QuantumRegister, QuantumCircuit, Aer, execute

qr = QuantumRegister(5, 'qr')
ghz = QuantumCircuit(qr)

ghz.h(qr[0])
ghz.cx(qr[0], qr[1])
ghz.cx(qr[1], qr[2])
ghz.cx(qr[2], qr[3])
ghz.cx(qr[3], qr[4])

# no measurement here when requesting the statevector
print(ghz.draw())

sim_backend = Aer.get_backend('statevector_simulator')
sim_result = execute(ghz, sim_backend).result()

# get_statevector() returns the statevector for the run
print(sim_result.get_statevector())
