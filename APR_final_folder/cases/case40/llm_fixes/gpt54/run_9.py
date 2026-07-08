from qiskit import QuantumCircuit
from qiskit.visualization import array_to_latex
from qiskit_aer import Aer

# Create a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Prepare |01>
# qubit 0 stays in |0>
# qubit 1 is flipped to |1>
qc.x(1)

# Apply Hadamard to both qubits
qc.h(0)
qc.h(1)

# Apply CNOT: control = qubit 0, target = qubit 1
qc.cx(0, 1)

# Apply Hadamard to both qubits again
qc.h(0)
qc.h(1)

# Get the unitary
backend = Aer.get_backend("unitary_simulator")
result = backend.run(qc).result()
unitary = result.get_unitary(qc)

array_to_latex(unitary, pretext="\\text{Circuit = }\n")


    from qiskit_aer import Aer
    

    result = backend.run(qc).result()