
from qiskit import QuantumRegister, QuantumCircuit, Aer, execute

# build GHZ on 5 qubits (no measurement)
qr = QuantumRegister(5, 'qr')
ghz = QuantumCircuit(qr)

ghz.h(qr[0])
ghz.cx(qr[0], qr[1])
ghz.cx(qr[1], qr[2])
ghz.cx(qr[2], qr[3])
ghz.cx(qr[3], qr[4])
ghz.barrier(qr)
print(ghz.draw())

# use Aer statevector simulator
sim_backend = Aer.get_backend('statevector_simulator')
sim_result = execute(ghz, sim_backend).result()
statevec = sim_result.get_statevector(ghz)   # or get_statevector(0)
print(statevec)
