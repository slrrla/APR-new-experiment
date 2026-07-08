
from qiskit import QuantumRegister, QuantumCircuit, Aer, execute
import numpy as np

q = QuantumRegister(1, 'q')
circuit = QuantumCircuit(q)

# apply X to qubit 0
circuit.x(q[0])

# use delay (not wait). unit can be 's' or 'dt' depending on your Terra version
circuit.delay(1e-6, q[0], unit='s')

# apply Rx(pi) to qubit 0
circuit.rx(np.pi, q[0])

backend = Aer.get_backend('statevector_simulator')
job = execute(circuit, backend)
result = job.result()

# get_statevector() normally does not accept a decimals argument
statevector = result.get_statevector(circuit)
print(statevector)
