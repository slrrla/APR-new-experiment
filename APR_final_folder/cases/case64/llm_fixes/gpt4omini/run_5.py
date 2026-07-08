from qiskit import QuantumCircuit
from qiskit.circuit import Parameter

# Define the parameter
theta1 = Parameter('θ1')

# Create a quantum circuit with 5 qubits
qc = QuantumCircuit(5)

# Apply RY gate to qubit 4
qc.ry(theta1, 4)

# Apply a controlled RY gate (using cx as an example control)
qc.crz(theta1, 0, 4)  # Controlled RY gate with qubit 0 as control and qubit 4 as target

# Draw the circuit
qc.draw("mpl")