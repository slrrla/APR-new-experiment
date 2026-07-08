from qiskit import *
from qiskit.providers.aer import Aer

n = 3
q = QuantumRegister(n)
c = ClassicalRegister(n)
qc = QuantumCircuit(q, c, name="circuit")

qc.x(0)  # Apply X gate to the first qubit
qc.measure(q, c)  # Measure all qubits into classical bits

# Use the QasmSimulator for executing the circuit
backend = Aer.get_backend('qasm_simulator')
res = execute(qc, backend, shots=1).result()
print("counts = " + str(res.get_counts()))