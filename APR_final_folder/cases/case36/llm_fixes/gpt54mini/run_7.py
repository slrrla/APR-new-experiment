from qiskit import QuantumCircuit, QuantumRegister, transpile
from qiskit_aer import AerSimulator
from qiskit.quantum_info import Statevector

# Create a 1-qubit circuit
qubit = QuantumRegister(1, 'qubit')
circuit = QuantumCircuit(qubit)

# Apply gates to the actual qubit object
circuit.x(qubit[0])

# Use delay instead of deprecated wait
circuit.delay(1e-6, qubit[0], unit='s')

# Apply RX(pi)
circuit.rx(3.1416, qubit[0])

# Simulate statevector
backend = AerSimulator(method="statevector")
compiled = transpile(circuit, backend)
result = backend.run(compiled).result()

# Retrieve statevector
state = result.get_statevector(compiled)
print(state)


  state = Statevector.from_instruction(circuit)
  print(state)