from qiskit import QuantumCircuit, transpile
from qiskit.visualization import array_to_latex
from qiskit_aer import Aer

# Create a 2-qubit circuit
qc = QuantumCircuit(2)

# Initial state:
# qubits start in |00> by default
# Set second qubit to |1>, so the state becomes |01>
qc.x(1)

# Apply Hadamard to both qubits
qc.h(0)
qc.h(1)

# Apply CNOT: control = qubit 0, target = qubit 1
qc.cx(0, 1)

# Apply Hadamard to both qubits
qc.h(0)
qc.h(1)

# Simulate the unitary
backend = Aer.get_backend("unitary_simulator")
tqc = transpile(qc, backend)
result = backend.run(tqc).result()
unitary = result.get_unitary()

array_to_latex(unitary, pretext="\\text{Circuit = }\n")


  qc.initialize([1, 0], 0)  # |0>
  qc.initialize([0, 1], 1)  # |1>