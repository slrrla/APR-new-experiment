from qiskit import QuantumRegister, QuantumCircuit, transpile
from qiskit_aer import Aer

qubit = QuantumRegister(1, "qubit")
circuit = QuantumCircuit(qubit)

circuit.x(qubit[0])
circuit.delay(1000, qubit[0], unit="ns")
circuit.rx(3.1416, qubit[0])

backend = Aer.get_backend("statevector_simulator")
tcircuit = transpile(circuit, backend)
job = backend.run(tcircuit)
result = job.result()
outputstate = result.get_statevector(tcircuit, decimals=3)
print(outputstate)
