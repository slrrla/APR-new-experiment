from math import pi

from qiskit import QuantumCircuit, QuantumRegister
from qiskit_aer import Aer

qubit = QuantumRegister(1, "qubit")
circuit = QuantumCircuit(qubit)

circuit.x(qubit[0])
circuit.delay(1, qubit[0], unit="us")
circuit.rx(pi, qubit[0])

backend = Aer.get_backend("statevector_simulator")
job = backend.run(circuit)
result = job.result()
outputstate = result.get_statevector(circuit)

print(outputstate)