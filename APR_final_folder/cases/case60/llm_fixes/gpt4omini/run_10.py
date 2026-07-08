from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator
from qiskit.transpiler import CouplingMap
from qiskit import transpile

c1 = QuantumCircuit(3)
c1.cnot(0, 1)  # Adding a CNOT between qubit 0 and 1
c1.cnot(1, 2)  # Adding a CNOT between qubit 1 and 2
c2 = transpile(c1, coupling_map=CouplingMap([[0, 1], [1, 2]]))
print(c2.layout.final_layout is None)  # Should now print False