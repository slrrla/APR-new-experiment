
from qiskit import QuantumCircuit, Aer, execute

# build a single-qubit circuit
qc = QuantumCircuit(1)
qc.x(0)

# add a delay of 1e-6 seconds (use unit='s')
qc.delay(1e-6, 0, unit='s')

# rotate around X by pi
qc.rx(3.1416, 0)

# simulate statevector
backend = Aer.get_backend('statevector_simulator')
job = execute(qc, backend)
result = job.result()

# get statevector for the circuit and print
state = result.get_statevector(qc, decimals=3)
print(state)
