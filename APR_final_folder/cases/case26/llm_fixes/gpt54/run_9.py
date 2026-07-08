counts = result_sim.get_counts(circuit)


from qiskit import QuantumCircuit, transpile
from qiskit_aer import QasmSimulator

# Build circuit
circuit = QuantumCircuit(2, 2)
circuit.h(0)
circuit.h(1)
circuit.cx(0, 1)
circuit.measure([0, 1], [0, 1])

# Backend
backend = QasmSimulator()

# Transpile and run
tcircuit = transpile(circuit, backend)
job = backend.run(tcircuit, shots=1024)
result = job.result()

# For a single circuit, get_counts() without arguments is safest
counts = result.get_counts()

print(counts)
print(circuit)


    from qiskit_aer import QasmSimulator
    

    from qiskit.providers.aer import QasmSimulator