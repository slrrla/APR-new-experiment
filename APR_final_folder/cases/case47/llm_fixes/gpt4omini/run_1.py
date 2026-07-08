from qiskit import *
from qiskit.providers.aer import QasmSimulator

n = 3
q = QuantumRegister(n)
c = ClassicalRegister(n)
qc = QuantumCircuit(q, c, name="circuit")
qc.x(0)
qc.measure(q, c)  # Measure all qubits to classical bits directly

# Use the correct backend for executing the circuit
res = execute(qc, QasmSimulator(), shots=1).result()
print("counts = " + str(res.get_counts()))