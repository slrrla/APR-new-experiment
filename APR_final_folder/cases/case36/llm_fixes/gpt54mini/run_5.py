from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

circuit = QuantumCircuit(1)
circuit.x(0)
circuit.delay(1e-6, 0, unit="s")
circuit.rx(3.1416, 0)

backend = AerSimulator(method="statevector")
result = backend.run(circuit).result()
outputstate = result.get_statevector(circuit)
print(outputstate)
