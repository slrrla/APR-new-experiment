
from qiskit import QuantumRegister, QuantumCircuit, Aer, execute
import numpy as np

# prepare 1 qubit circuit
qr = QuantumRegister(1, 'q')
circuit = QuantumCircuit(qr)

# X gate
circuit.x(qr[0])

# Insert a 1e-6 second delay (replace or remove as needed)
circuit.delay(1e-6, qr[0], unit='s')

# RX(pi) rotation
circuit.rx(3.1416, qr[0])

# Run statevector simulator
backend = Aer.get_backend('statevector_simulator')  # or Aer.get_backend('aer_simulator') for newer Aer
job = execute(circuit, backend)
result = job.result()

# get statevector and round for printing
state = result.get_statevector(circuit)
print(np.round(state, 3))
