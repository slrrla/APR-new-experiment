circuits = c.bind_parameters({c.parameters[0]: 2})
  

from qiskit.circuit import Parameter, QuantumCircuit
from qiskit_aer import Aer
from qiskit import transpile

# Parameterized base circuit
beta = Parameter('θ')
circ = QuantumCircuit(3)
circ.crx(beta, 2, 0)

# Add one control to the whole circuit
c1 = circ.control(1)

# Add measurements to all qubits
c1.measure_all()

# Bind parameter BEFORE transpilation
bound_circuit = c1.assign_parameters({beta: 2.0})

# Simulate
backend = Aer.get_backend('aer_simulator')
compiled = transpile(bound_circuit, backend)

job = backend.run(compiled, shots=1024)
counts = job.result().get_counts()
print(counts)


  from qiskit_aer import Aer
  

  from qiskit import Aer