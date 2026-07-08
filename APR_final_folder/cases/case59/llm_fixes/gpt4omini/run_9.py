from qiskit.circuit import Parameter, QuantumCircuit
from qiskit.circuit.library import RXGate
from qiskit import Aer, transpile

beta = Parameter('θ')
circ = QuantumCircuit(3)
circ.crx(beta, 2, 0)

# Create a controlled version of the circuit
c1 = circ.control(1)

# Measure all qubits in the original circuit, not in the controlled one
circ.measure_all()

# Bind the parameter before transpiling
bound_circuit = circ.bind_parameters({beta: 2})

backend = Aer.get_backend('aer_simulator')
c = transpile(bound_circuit, backend)

job = backend.run(c)
counts = job.result().get_counts()
print(counts)