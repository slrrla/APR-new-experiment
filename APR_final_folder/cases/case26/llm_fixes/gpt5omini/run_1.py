
from qiskit import QuantumCircuit, transpile, Aer

# build circuit
circuit = QuantumCircuit(2)
circuit.h(0)
circuit.h(1)
circuit.cx(0, 1)
circuit.measure_all()

# get Aer simulator backend (recommended public API)
backend = Aer.get_backend('aer_simulator')

# transpile and run
transpiled = transpile(circuit, backend)
job = backend.run(transpiled, shots=1024)
result = job.result()

# get counts (use no-arg form or the transpiled circuit)
counts = result.get_counts()            # or result.get_counts(transpiled)
print(counts)
print(circuit)
