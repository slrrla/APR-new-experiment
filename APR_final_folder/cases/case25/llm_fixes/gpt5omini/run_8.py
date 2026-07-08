
from qiskit import QuantumCircuit, assemble
from qiskit import Aer
from qiskit.quantum_info import Statevector
from qiskit.tools.visualization import plot_histogram

bit = 3

# Build circuit (gates only)
circ_no_meas = QuantumCircuit(bit)
circ_no_meas.x(0)
circ_no_meas.x(1)
circ_no_meas.ccx(0, 1, 2)

# Get the statevector BEFORE any measurements
statevector = Statevector.from_instruction(circ_no_meas)
print(statevector)

# Build circuit with measurement for sampling/counts
circ_with_meas = QuantumCircuit(bit, bit)
circ_with_meas.x(0)
circ_with_meas.x(1)
circ_with_meas.ccx(0, 1, 2)
circ_with_meas.measure(range(bit), range(bit))

# Run QASM simulator to get counts
qasm_backend = Aer.get_backend('qasm_simulator')
qobj = assemble(circ_with_meas)
counts = qasm_backend.run(qobj).result().get_counts()
print(counts)

# Save results to file (append)
with open('result.txt', 'a') as f:
    print(f'011 - {statevector} - {counts}', file=f)

# Plot histogram (same call as before)
plot_histogram([counts], legend=['Simulator'])
