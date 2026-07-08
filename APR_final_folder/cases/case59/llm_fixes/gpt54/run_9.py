circuits = c.bind_parameters({c.parameters[0]: 2})
  

  assign_parameters({beta: 2})
  

from qiskit.circuit import Parameter, QuantumCircuit
from qiskit import transpile

# Use the Aer import that matches modern Qiskit setups
try:
    from qiskit_aer import Aer
except ImportError:
    from qiskit import Aer

beta = Parameter('θ')

# Base circuit
circ = QuantumCircuit(3)
circ.crx(beta, 2, 0)

# Add one extra control to the whole circuit
c1 = circ.control(1)

# Add measurements to all qubits
c1.measure_all()

# Backend
backend = Aer.get_backend('aer_simulator')

# Bind/assign the parameter using the actual Parameter object
bound_circuit = c1.assign_parameters({beta: 2})

# Transpile the bound circuit for the backend
compiled = transpile(bound_circuit, backend)

# Run
job = backend.run(compiled, shots=1024)
counts = job.result().get_counts()

print(counts)


    circuit.assign_parameters(...)
    

    circuit.bind_parameters(...)
    

    from qiskit_aer import Aer
    

    from qiskit import Aer