from qiskit.circuit import Parameter, QuantumCircuit
from qiskit_aer import Aer
from qiskit import transpile

beta = Parameter('θ')

# Base circuit
circ = QuantumCircuit(3)
circ.crx(beta, 2, 0)

# Add one more control qubit to the whole circuit
c1 = circ.control(1)

# Add measurements
c1.measure_all()

# Bind parameters explicitly using the original Parameter object
bound_circuit = c1.assign_parameters({beta: 2.0})

# Simulate
backend = Aer.get_backend("aer_simulator")
compiled = transpile(bound_circuit, backend)

job = backend.run(compiled, shots=1024)
counts = job.result().get_counts()

print(counts)


  compiled = transpile(c1, backend)
  compiled = compiled.assign_parameters({beta: 2.0})