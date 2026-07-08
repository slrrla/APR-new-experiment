from qiskit import QuantumCircuit
from qiskit.circuit import Parameter

theta1 = Parameter('θ1')

# Build the 1-qubit operation to be controlled
base = QuantumCircuit(1)
base.ry(theta1, 0)

# Convert to gate, then make it controlled by 4 qubits
cgate = base.to_gate().control(4, ctrl_state='0000')

# Create the full 5-qubit circuit and append the controlled gate
qc = QuantumCircuit(5)
qc.append(cgate, [0, 1, 2, 3, 4])

qc.draw("mpl")
