from qiskit import QuantumCircuit, Aer, transpile, assemble, execute
from qiskit.visualization import plot_state_qsphere
from qiskit.quantum_info import Statevector

# Create a quantum circuit with 2 qubits
mycircuit = QuantumCircuit(2)
mycircuit.h(0)      # Apply Hadamard gate to qubit 0
mycircuit.cx(0, 1)  # Apply CNOT gate with control qubit 0 and target qubit 1

# Simulate the circuit to get the statevector
backend = Aer.get_backend('statevector_simulator')
transpiled_circuit = transpile(mycircuit, backend)
qobj = assemble(transpiled_circuit)
result = execute(transpiled_circuit, backend).result()
new_sv = result.get_statevector()

# Visualize the state
plot_state_qsphere(new_sv)