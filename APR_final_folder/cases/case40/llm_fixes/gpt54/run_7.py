from qiskit import QuantumCircuit
from qiskit.visualization import array_to_latex

# For modern Qiskit installations
from qiskit_aer import Aer

# Create a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Prepare |01>:
# qubit 0 stays in |0> by default
# qubit 1 is flipped to |1>
qc.x(1)

# Apply Hadamard to both qubits
qc.h(0)
qc.h(1)

# Apply CNOT: control=0, target=1
qc.cx(0, 1)

# Apply Hadamard to both qubits
qc.h(0)
qc.h(1)

# Get the unitary
usim = Aer.get_backend("unitary_simulator")
result = usim.run(qc).result()
unitary = result.get_unitary(qc)

array_to_latex(unitary, pretext="\\text{Circuit = }\n")


    from qiskit import Aer
    

    from qiskit_aer import Aer
    

    qobj = assemble(qc)
    usim.run(qobj)
    

    usim.run(qc)