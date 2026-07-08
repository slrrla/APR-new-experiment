
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, execute, Aer
from qiskit.providers.aer import AerSimulator

n = 3
q = QuantumRegister(n)
c = ClassicalRegister(n)
qc = QuantumCircuit(q, c, name="circuit")

# apply X to qubit 0 (explicit register reference)
qc.x(q[0])

# measure qubits explicitly into corresponding classical bits (same mapping as original)
qc.measure([q[1], q[0], q[2]], [c[1], c[0], c[2]])

# create AerSimulator (choose method if desired)
sim = AerSimulator()                     # default simulator
# or to request statevector-based internals (if supported): AerSimulator(method='statevector')

# run the circuit
result = execute(qc, sim, shots=1).result()
print("counts =", result.get_counts())
