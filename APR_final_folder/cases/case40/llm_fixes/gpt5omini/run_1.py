from qiskit import QuantumCircuit, transpile
from qiskit.visualization import array_to_latex
from qiskit_aer import AerSimulator

# Build circuit and prepare |0> (qubit 0) and |1> (qubit 1)
qc = QuantumCircuit(2)
qc.initialize([1, 0], 0)   # set qubit 0 to |0>
qc.initialize([0, 1], 1)   # set qubit 1 to |1>

# Apply gates
qc.h([0, 1])
qc.cx(0, 1)
qc.h([0, 1])

# Simulate unitary
sim = AerSimulator(method='unitary')
qc_t = transpile(qc, sim)
job = sim.run(qc_t)
result = job.result()
unitary = result.get_unitary(qc_t)   # unitary matrix of the circuit

array_to_latex(unitary, pretext="\\text{Circuit = }\\;")
