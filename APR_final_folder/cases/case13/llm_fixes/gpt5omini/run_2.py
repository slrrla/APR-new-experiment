
from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

# build inner as a Gate
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)
inner_gate = inner_level.to_gate()          # convert inner circuit to a Gate

# build outer using the inner gate
outer_level = QuantumCircuit(2, name='outer')
outer_level.append(inner_gate, [0, 1])
outer_gate = outer_level.to_gate()          # convert outer circuit to a Gate

# create the controlled version of outer_gate (one control qubit)
controlled_outer = outer_gate.control()     # returns a ControlledGate

# append the controlled gate to qc
# ordering: control qubit(s) first, then target qubits
qc.append(controlled_outer, [0, 1, 2])
