from qiskit import QuantumRegister, QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit import transpile

# Create a 1-qubit circuit
qubit = QuantumRegister(1, 'qubit')
circuit = QuantumCircuit(qubit)

# Apply gates to the actual qubit, not the register
circuit.x(qubit[0])
circuit.rx(3.1416, qubit[0])

# Statevector simulation
backend = AerSimulator(method="statevector")
compiled_circuit = transpile(circuit, backend)
result = backend.run(compiled_circuit).result()

outputstate = result.get_statevector(compiled_circuit)
print(outputstate)


circuit.delay(1000, qubit[0], unit="dt")