
from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

outer_level = QuantumCircuit(2, name='outer')
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)
outer_level.append(inner_level, [0, 1])

# Convert the outer subcircuit to a Gate (or Instruction) before controlling it
outer_gate = outer_level.to_gate()         # or: outer_level.to_instruction()
controlled_outer = outer_gate.control()   # default: 1 control qubit

# When appending, the control qubits are first in the wire ordering.
# Here we map control -> qc qubit 0, targets -> qc qubits 1 and 2
qc.append(controlled_outer, [0, 1, 2])
