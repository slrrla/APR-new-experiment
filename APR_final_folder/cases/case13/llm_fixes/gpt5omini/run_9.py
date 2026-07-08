
from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

# inner subcircuit -> convert to instruction when appending
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)

outer_level = QuantumCircuit(2, name='outer')
outer_level.append(inner_level.to_instruction(), [0, 1])

# convert outer to a Gate and make controlled version
controlled_outer = outer_level.to_gate().control()  # single control

# append controlled gate to qc; control qubit must come first
# here we use qubit 2 as control and qubits 0,1 as targets
qc.append(controlled_outer, [2, 0, 1])
