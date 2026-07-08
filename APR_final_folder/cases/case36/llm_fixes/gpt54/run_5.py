from qiskit import QuantumCircuit
from qiskit_aer import Aer
from qiskit import transpile

circuit = QuantumCircuit(1)

circuit.x(0)
circuit.delay(1000, 0, unit='ns')
circuit.rx(3.1416, 0)

backend = Aer.get_backend('statevector_simulator')
tcircuit = transpile(circuit, backend)
result = backend.run(tcircuit).result()
outputstate = result.get_statevector(tcircuit, decimals=3)
print(outputstate)
