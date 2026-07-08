
from qiskit import QuantumCircuit, transpile, Aer
from qiskit.providers.aer import AerSimulator

# build circuit
circuit = QuantumCircuit(2)
circuit.h(0)
circuit.h(1)
circuit.cx(0, 1)
circuit.measure_all()

# choose simulator backend
backend = AerSimulator()  # preferred in current Aer versions
# compile/transpile for the backend
compiled = transpile(circuit, backend)
# run and get results
job_sim = backend.run(compiled, shots=1024)
result_sim = job_sim.result()

# get counts (no argument is robust)
counts = result_sim.get_counts()
print(counts)
print(circuit)
