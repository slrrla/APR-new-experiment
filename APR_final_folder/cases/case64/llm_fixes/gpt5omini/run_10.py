
from qiskit import QuantumCircuit
from qiskit.circuit import Parameter
from qiskit.circuit.library import RYGate

theta1 = Parameter('θ1')

qc = QuantumCircuit(5)

# create a controlled-RY with 4 control qubits
# ctrl_state can be an integer or a bitstring; here '0000' means trigger when all controls are 0
cry = RYGate(theta1).control(4, ctrl_state='0000')

# append with controls first, then the target (target is qubit index 4)
qc.append(cry, qargs=[0, 1, 2, 3, 4])

qc.draw("mpl")
