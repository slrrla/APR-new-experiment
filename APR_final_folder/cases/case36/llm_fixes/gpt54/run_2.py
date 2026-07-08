from qiskit import QuantumCircuit
from qiskit_aer import Aer

circuit = QuantumCircuit(1)
circuit.x(0)
circuit.delay(1000, 0, unit="ns")
circuit.rx(3.1416, 0)

backend = Aer.get_backend('statevector_simulator')
result = backend.run(circuit).result()
outputstate = result.get_statevector(circuit, decimals=3)
print(outputstate)
