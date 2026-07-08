from qiskit import *
from qiskit.providers.aer import *

n = 3
q = QuantumRegister(n)
c = ClassicalRegister(n)
qc = QuantumCircuit(q, c, name="circuit")

qc.x(0)  # Apply X gate to the first qubit
qc.measure([1, 0, 2], [1, 0, 2])  # Measure qubits into classical bits

# Use QasmSimulator correctly without backend options
res_Qasm = execute(qc, QasmSimulator(), shots=1).result()
print("counts = " + str(res_Qasm.get_counts()))
