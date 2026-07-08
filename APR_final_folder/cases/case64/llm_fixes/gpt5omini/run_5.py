
from qiskit import QuantumCircuit
from qiskit.circuit import Parameter
from qiskit.circuit.library import RYGate

theta1 = Parameter('θ1')

qc = QuantumCircuit(5)

# single-qubit RY on qubit 4 if needed as base (not required if we want the multi-controlled RY directly)
# qc.ry(theta1, 4)

# build a 4-control RY gate and append it to the circuit
ry_gate = RYGate(theta1)
controlled_ry = ry_gate.control(4, ctrl_state='0' * 4)  # ctrl_state can be a bitstring e.g. '0000' or '1111'
qc.append(controlled_ry, [0, 1, 2, 3, 4])  # first four entries are controls, last is target

qc.draw("mpl")
