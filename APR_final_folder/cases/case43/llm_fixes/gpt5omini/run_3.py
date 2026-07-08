
from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

outer = QuantumCircuit(2, name='outer')
inner = QuantumCircuit(2, name='inner')
inner.x(0)

# convert inner subcircuit to an instruction and append to outer
outer.append(inner.to_instruction(), [0, 1])

# convert outer to a Gate and create a single-controlled version
outer_gate = outer.to_gate()
controlled_outer = outer_gate.control()  # one control qubit by default

# append controlled gate to qc: control qubit must come first, then targets
# here we want qubit 2 as control and qubits 0,1 as targets
qc.append(controlled_outer, [2, 0, 1])
