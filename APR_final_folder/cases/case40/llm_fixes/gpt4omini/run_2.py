from qiskit import *
from qiskit.visualization import *

# Creating a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Resetting both qubits to |0⟩ and then applying X gate to the second qubit to set it to |1⟩
qc.reset(0)
qc.reset(1)
qc.x(1)

# Applying Hadamard to both qubits
qc.h(0)
qc.h(1)

# Applying CNOT operator, where the controller qubit is the first qubit and the target qubit is the second qubit
qc.cx(0, 1)

# Applying Hadamard to both qubits again
qc.h(0)
qc.h(1)

# Displaying the circuit
display(qc.draw()) 

# Running the unitary simulator
usim = Aer.get_backend('unitary_simulator')
qobj = assemble(qc)
unitary = usim.run(qobj).result().get_unitary()
array_to_latex(unitary, pretext="\\text{Circuit = }\n")