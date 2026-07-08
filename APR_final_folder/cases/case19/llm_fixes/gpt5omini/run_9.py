
from qiskit import QuantumCircuit
from qiskit.circuit.library import CXGate
import qiskit.quantum_info as qi

qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0,1)

qc.draw('mpl')

# valid: Pauli-label example (single-qubit Pauli chars only)
qi.Operator.from_label('HI')

# correct ways to get the CX operator:
op_from_gate = qi.Operator(CXGate())    # construct from the CX gate
op_from_circuit = qi.Operator(qc)       # construct from the circuit's unitary

# use whichever operator object you need
# e.g. print(op_from_gate.data) or inspect op_from_circuit
