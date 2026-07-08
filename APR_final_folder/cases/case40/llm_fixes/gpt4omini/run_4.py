from qiskit import *
from qiskit.visualization import *
# Creating a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Set the state of the first qubit to |0⟩ (default) and set the state of the second qubit to |1⟩ using X gate
qc.x(1)

# Applying Hadamard to both qubits
qc.h(0)
qc.h(1)

# Applying CNOT operator, where the controller qubit is the first qubit and the target qubit is the second qubit
qc.cx(0, 1)

# Applying Hadamard to both qubits again
qc.h(0)
qc.h(1)

# Measure the qubits to see the results
qc.measure_all()

# Display the circuit
print(qc.draw())

# Simulating the circuit using the unitary simulator
usim = Aer.get_backend('unitary_simulator')
qobj = assemble(qc)
unitary = usim.run(qobj).result().get_unitary()
array_to_latex(unitary, pretext="\\text{Circuit = }\n")