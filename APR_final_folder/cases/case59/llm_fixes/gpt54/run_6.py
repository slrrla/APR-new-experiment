from qiskit.circuit import Parameter, QuantumCircuit
from qiskit_aer import Aer
from qiskit import transpile

beta = Parameter('θ')

# Base circuit
circ = QuantumCircuit(3)
circ.crx(beta, 2, 0)

# Add one control qubit to the whole circuit
c1 = circ.control(1)

# Add measurements
c1.measure_all()

# Backend
backend = Aer.get_backend("aer_simulator")

# Transpile first
tcirc = transpile(c1, backend)

# Bind parameter on the transpiled circuit
bound_circ = tcirc.assign_parameters({beta: 2.0})

# Run
job = backend.run(bound_circ, shots=1024)
counts = job.result().get_counts()

print(counts)