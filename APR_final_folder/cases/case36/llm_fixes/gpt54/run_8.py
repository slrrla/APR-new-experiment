from math import pi
from qiskit import QuantumCircuit, QuantumRegister, transpile
from qiskit_aer import AerSimulator

qubit = QuantumRegister(1, "qubit")
circuit = QuantumCircuit(qubit)

circuit.x(qubit[0])
circuit.delay(1000, qubit[0], unit="ns")   # 1e-6 s = 1000 ns
circuit.rx(pi, qubit[0])

# Save the final statevector for retrieval from AerSimulator
circuit.save_statevector()

backend = AerSimulator(method="statevector")
compiled = transpile(circuit, backend)
result = backend.run(compiled).result()

outputstate = result.get_statevector(compiled)
print(outputstate)