
from qiskit import QuantumCircuit, Aer, assemble
from qiskit.visualization import array_to_latex

qc = QuantumCircuit(2)

# default state is |0>|0>, set second qubit to |1> using unitary X
qc.x(1)

# apply gates
qc.h(0)
qc.h(1)
qc.cx(0, 1)
qc.h(0)
qc.h(1)

# get unitary from Aer unitary simulator
backend = Aer.get_backend('unitary_simulator')
qobj = assemble(qc)
result = backend.run(qobj).result()
unitary = result.get_unitary(qc)  # or result.get_unitary()
array_to_latex(unitary, pretext="\\text{Circuit = }\n")
