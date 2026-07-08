from qiskit import QuantumCircuit, QuantumRegister, Aer, execute
import numpy as np

qubit = QuantumRegister(1, 'qubit')
circuit = QuantumCircuit(qubit)

circuit.x(qubit[0])
circuit.rx(np.pi, qubit[0])

backend = Aer.get_backend('statevector_simulator')
job = execute(circuit, backend)
result = job.result()
outputstate = result.get_statevector(circuit)

print(outputstate)