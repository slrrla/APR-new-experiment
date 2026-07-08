from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit_aer import AerSimulator

n = 3
q = QuantumRegister(n, "q")
c = ClassicalRegister(n, "c")
qc = QuantumCircuit(q, c, name="circuit")

qc.x(q[0])
qc.measure([q[1], q[0], q[2]], [c[1], c[0], c[2]])

# Use AerSimulator for sampled measurement counts
backend = AerSimulator()
result = backend.run(qc, shots=1).result()

print("counts =", result.get_counts(qc))


    from qiskit_aer import StatevectorSimulator
    backend = StatevectorSimulator()
    result = backend.run(qc_without_measurements).result()
    state = result.get_statevector()