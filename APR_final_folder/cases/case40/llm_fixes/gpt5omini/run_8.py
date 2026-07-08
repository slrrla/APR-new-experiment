
from qiskit import QuantumCircuit, Aer, transpile, assemble
from qiskit.visualization import array_to_latex

qc = QuantumCircuit(2)

# Prepare |0> on qubit 0 and |1> on qubit 1:
# Option A: initialize with statevectors
qc.initialize([1, 0], 0)   # |0> on qubit 0
qc.initialize([0, 1], 1)   # |1> on qubit 1

# Option B (equivalent): reset then X on qubit 1
# qc.reset(0)
# qc.reset(1)
# qc.x(1)

# Apply the circuit
qc.h([0, 1])
qc.cx(0, 1)
qc.h([0, 1])

# Use Aer simulator and request the unitary
backend = Aer.get_backend('aer_simulator')
qc.save_unitary()                     # ask simulator to save the unitary
tqc = transpile(qc, backend)
qobj = assemble(tqc)
result = backend.run(qobj).result()

# Extract unitary (modern Aer returns it in result.data())
unitary = result.data()['unitary']

array_to_latex(unitary, pretext="\\text{Circuit = }\n")
