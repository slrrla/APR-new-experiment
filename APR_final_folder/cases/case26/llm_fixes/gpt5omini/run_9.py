
from qiskit import transpile, QuantumCircuit
from qiskit.providers.aer import QasmSimulator

circuit = QuantumCircuit(2)
circuit.h(0)
circuit.h(1)
circuit.cx(0,1)
circuit.measure_all()

backend = QasmSimulator()

# transpile and keep the transpiled circuit object
transpiled_circ = transpile(circuit, backend)

job_sim = backend.run(transpiled_circ, shots=1024)
result_sim = job_sim.result()

# Request counts for the executed circuit (or omit the argument)
counts = result_sim.get_counts(transpiled_circ)
# alternatively: counts = result_sim.get_counts()  # returns first experiment's counts

print(counts)
print(transpiled_circ)
