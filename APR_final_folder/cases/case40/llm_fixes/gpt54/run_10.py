qc.initialize(0,0)
  qc.initialize(0,0)
  

from qiskit import QuantumCircuit
from qiskit.visualization import array_to_latex
from qiskit_aer import Aer

# Create a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Prepare |01> from the default |00>
qc.x(1)

# Apply Hadamard to both qubits
qc.h(0)
qc.h(1)

# Apply CNOT: control = qubit 0, target = qubit 1
qc.cx(0, 1)

# Apply Hadamard to both qubits
qc.h(0)
qc.h(1)

# Draw if needed
print(qc.draw())

# Get unitary
usim = Aer.get_backend("unitary_simulator")
result = usim.run(qc).result()
unitary = result.get_unitary(qc)

array_to_latex(unitary, pretext="\\text{Circuit = }\n")


    from qiskit_aer import Aer