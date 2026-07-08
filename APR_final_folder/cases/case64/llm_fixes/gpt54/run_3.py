from qiskit import QuantumCircuit
from qiskit.circuit import Parameter

theta1 = Parameter('θ1')

# Create the base gate/circuit
base = QuantumCircuit(1)
base.ry(theta1, 0)

# Convert to a gate and add 4 controls with control state 0
controlled_gate = base.to_gate().control(4, ctrl_state=0)

# Create the full circuit: 4 control qubits + 1 target qubit
qc = QuantumCircuit(5)
qc.append(controlled_gate, [0, 1, 2, 3, 4])

qc.draw("mpl")
