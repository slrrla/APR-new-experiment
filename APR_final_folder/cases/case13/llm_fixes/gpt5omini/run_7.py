
from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

# create inner subcircuit and convert to a Gate
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)
inner_gate = inner_level.to_gate()

# create outer circuit that uses the inner gate, then convert outer to a Gate
outer_level = QuantumCircuit(2, name='outer')
outer_level.append(inner_gate, [0, 1])
outer_gate = outer_level.to_gate()

# make a controlled version of the outer gate and append to main circuit
controlled_outer = outer_gate.control()  # optionally control(num_ctrl_qubits=1, label='c_outer')
qc.append(controlled_outer, [0, 1, 2])
