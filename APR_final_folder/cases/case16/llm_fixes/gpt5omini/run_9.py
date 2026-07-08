
from qiskit import QuantumCircuit, Aer, execute

# Create a circuit for the GHZ state without measurements for statevector extraction
ghz_sv = QuantumCircuit(5)
ghz_sv.h(0)
ghz_sv.cx(0,1)
ghz_sv.cx(1,2)
ghz_sv.cx(2,3)
ghz_sv.cx(3,4)

# Get statevector from Aer statevector simulator
backend = Aer.get_backend('statevector_simulator')
result = execute(ghz_sv, backend).result()
statevector = result.get_statevector()   # no index needed in modern APIs
print(statevector)

# If you also want measured results (counts), use a separate circuit with measurements:
measured = QuantumCircuit(5, 5)
measured.h(0)
measured.cx(0,1)
measured.cx(1,2)
measured.cx(2,3)
measured.cx(3,4)
measured.barrier(range(5))
measured.measure(range(5), range(5))

# Run a sampler/backend for measurements (qasm_simulator)
qasm_backend = Aer.get_backend('qasm_simulator')
counts = execute(measured, qasm_backend, shots=1024).result().get_counts()
print(counts)
