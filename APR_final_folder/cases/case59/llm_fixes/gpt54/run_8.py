from qiskit.circuit import Parameter, QuantumCircuit
from qiskit_aer import Aer
from qiskit import transpile

# Define parameter
beta = Parameter('θ')

# Build base circuit
circ = QuantumCircuit(3)
circ.crx(beta, 2, 0)

# Add one control to the whole circuit
c1 = circ.control(1)

# Add measurements
c1.measure_all()

# Bind parameter before transpilation
bound_circuit = c1.assign_parameters({beta: 2})

# Backend
backend = Aer.get_backend('aer_simulator')

# Transpile and run
compiled = transpile(bound_circuit, backend)
job = backend.run(compiled)
counts = job.result().get_counts()

print(counts)


  from qiskit_aer import Aer
  

  from qiskit import Aer
  

  bound_circuit = c1.assign_parameters({beta: 2})
  

  bound_circuit = c1.bind_parameters({beta: 2})