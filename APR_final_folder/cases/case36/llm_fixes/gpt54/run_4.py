from qiskit import QuantumRegister, QuantumCircuit
from qiskit_aer import Aer

qubit = QuantumRegister(1, 'qubit')
circuit = QuantumCircuit(qubit)

circuit.x(qubit[0])
circuit.delay(1000, qubit[0], unit='ns')  # 1e-6 s = 1000 ns
circuit.rx(3.1416, qubit[0])

backend = Aer.get_backend('statevector_simulator')
result = backend.run(circuit).result()
outputstate = result.get_statevector(circuit, decimals=3)
print(outputstate)
