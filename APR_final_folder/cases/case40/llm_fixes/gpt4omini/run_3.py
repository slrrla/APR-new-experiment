from qiskit import QuantumCircuit, Aer, transpile, assemble
from qiskit.visualization import array_to_latex

# Creating a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Set the state of the first qubit to |0⟩ (default) and the second qubit to |1⟩ by applying X gate
qc.x(1)

# Applying Hadamard to both qubits
qc.h(0)
qc.h(1)

# Applying CNOT operator, where the controller qubit is the first qubit and the target qubit is the second qubit
qc.cx(0, 1)

# Applying Hadamard to both qubits again
qc.h(0)
qc.h(1)

# Display the circuit
# display(qc.draw()) 
usim = Aer.get_backend('unitary_simulator')
# Transpile the circuit for the backend
transpiled_qc = transpile(qc, usim)
qobj = assemble(transpiled_qc)
unitary = usim.run(qobj).result().get_unitary()
array_to_latex(unitary, pretext="\\text{Circuit = }\n")