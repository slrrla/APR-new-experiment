from qiskit import QuantumRegister, QuantumCircuit, transpile
from qiskit_aer import Aer

qubit = QuantumRegister(1, "qubit")
circuit = QuantumCircuit(qubit)

circuit.x(qubit[0])
circuit.delay(1e-6, qubit[0], unit="s")
circuit.rx(3.1416, qubit[0])

backend = Aer.get_backend("statevector_simulator")
compiled = transpile(circuit, backend)
job = backend.run(compiled)
result = job.result()

outputstate = result.get_statevector(compiled, decimals=3)
print(outputstate)