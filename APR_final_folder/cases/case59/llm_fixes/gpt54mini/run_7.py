from qiskit.circuit import Parameter, QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit import transpile

beta = Parameter('θ')

# Build the circuit
circ = QuantumCircuit(3)
circ.crx(beta, 2, 0)
circ.measure_all()

# Bind the parameter
circ = circ.assign_parameters({beta: 2})

# Simulate
backend = AerSimulator()
tcirc = transpile(circ, backend)
job = backend.run(tcirc)
counts = job.result().get_counts()

print(counts)


  gate = circ.to_gate()
  cgate = gate.control(1)