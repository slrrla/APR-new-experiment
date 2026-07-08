
from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

# inner subcircuit (two targets)
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)

# outer circuit that contains the inner circuit
outer_level = QuantumCircuit(2, name='outer')
outer_level.append(inner_level.to_gate(), [0, 1])

# convert outer_level to a Gate, then create a controlled gate (1 control by default)
outer_gate = outer_level.to_gate()
controlled_outer = outer_gate.control()  # one control qubit

# when appending, list control qubits first, then target qubits
# here qubit 2 is the control and qubits 0,1 are the targets
qc.append(controlled_outer, [2, 0, 1])
