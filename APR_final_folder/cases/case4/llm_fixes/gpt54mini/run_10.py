from qiskit import Aer
from qiskit.circuit.library import CDKMRippleCarryAdder

# Create the main adder circuit
adder = CDKMRippleCarryAdder(8)

# Create two input circuits
p = QuantumCircuit(8)
p.x(0)  # Applying X gate on the first qubit

q = QuantumCircuit(8)
q.x(0)  # Applying X gate on the first qubit

# Compose p and q into the adder circuit
adder.compose(p, [0, 1, 2, 3, 4, 5, 6, 7], inplace=True, front=True)
adder.compose(q, [0, 1, 2, 3, 4, 5, 6, 7], inplace=True, front=True)

# Set the backend and run the job
backend = Aer.get_backend('statevector_simulator')
job = backend.run(adder)