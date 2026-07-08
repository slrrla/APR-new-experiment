from qiskit import QuantumCircuit, assemble, Aer
from qiskit.visualization import array_to_latex

# Creating a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Applying Hadamard to both qubits
qc.h(0)
qc.h(1)

# Applying CNOT operator, control = first qubit, target = second qubit
qc.cx(0, 1)

# Applying Hadamard to both qubits
qc.h(0)
qc.h(1)

# Display circuit if needed
# print(qc.draw())

usim = Aer.get_backend('unitary_simulator')
qobj = assemble(qc)
unitary = usim.run(qobj).result().get_unitary()
array_to_latex(unitary, pretext="\\text{Circuit = }\n")
