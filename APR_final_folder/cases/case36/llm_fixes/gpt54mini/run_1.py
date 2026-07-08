from qiskit import QuantumCircuit, QuantumRegister, transpile
from qiskit.circuit import Delay, Duration
from qiskit_aer import AerSimulator

qubit = QuantumRegister(1, 'qubit')
circuit = QuantumCircuit(qubit)

circuit.x(qubit[0])
circuit.delay(1, qubit[0], unit="us")
circuit.rx(3.1416, qubit[0])

backend = AerSimulator(method="statevector")
tqc = transpile(circuit, backend)
result = backend.run(tqc).result()
print(result.get_statevector(tqc))
