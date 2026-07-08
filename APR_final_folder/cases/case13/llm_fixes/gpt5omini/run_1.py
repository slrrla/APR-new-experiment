
from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

outer_level = QuantumCircuit(2, name='outer')
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)

# convert inner_level to an instruction before appending it into outer_level
outer_level.append(inner_level.to_instruction(), [0, 1])

# convert outer_level to a gate, then create a controlled version
controlled_outer = outer_level.to_gate().control()

# append the controlled gate to qc. The list maps control followed by the original target qubits.
qc.append(controlled_outer, [0, 1, 2])
