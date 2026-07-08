
from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator
from qiskit.visualization import array_to_latex

qc = QuantumCircuit(2)
# gates that define the unitary
qc.h([0, 1])
qc.cx(0, 1)
qc.h([0, 1])

# get unitary directly (no Aer required)
unitary = Operator(qc).data
array_to_latex(unitary, pretext="\\text{Circuit = }\n")
