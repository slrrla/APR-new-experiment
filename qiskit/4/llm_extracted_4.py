from qiskit import Aer
from qiskit.circuit import QuantumCircuit
from qiskit.circuit.library.arithmetic import CDKMRippleCarryAdder

# Create two quantum circuits, each with 8 qubits
p = QuantumCircuit(8)
p.x(0)  # Apply X gate on qubit 0
q = QuantumCircuit(8)
q.x(0)  # Apply X gate on qubit 0

# Create the adder with correct parameters
adder = CDKMRippleCarryAdder(8)

# Compose correctly using indices in range 0 to 7
adder.compose(p, [0, 1, 2, 3, 4, 5, 6, 7], inplace=True, front=True)
adder.compose(q, [0, 1, 2, 3, 4, 5, 6, 7], inplace=True, front=True)

# Execute on statevector simulator backend
backend = Aer.get_backend('statevector_simulator')
job = backend.run(adder)