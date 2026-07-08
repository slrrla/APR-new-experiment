
from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)

outer_level = QuantumCircuit(2, name='outer')
# convert the subcircuit to a Gate before appending
outer_level.append(inner_level.to_gate(), [0, 1])

# convert outer circuit to a Gate, then create a controlled version
controlled_outer = outer_level.to_gate().control()

# when appending a ControlledGate, control qubits come first.
# here: qubit 2 is the control, qubits 0 and 1 are the targets
qc.append(controlled_outer, [2, 0, 1])
