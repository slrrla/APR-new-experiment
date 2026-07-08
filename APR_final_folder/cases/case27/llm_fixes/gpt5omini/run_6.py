
from math import pi
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

def IQFT(circuit, qin, n):
    # swap qubits to reverse order
    for i in range(n // 2):
        circuit.swap(qin[i], qin[n - 1 - i])
    # For each qubit j, first apply controlled-phase gates from controls <-> > j, then H
    for j in range(n):
        for k in range(j):
            # control is qin[j], target is qin[k]
            # use cp (controlled phase) instead of deprecated cu1
            circuit.cp(-pi / (2 ** (j - k)), qin[j], qin[k])
        circuit.h(qin[j])

# --- circuit preparation and execution ---
n = 3
qin = QuantumRegister(n)
cr = ClassicalRegister(n)
circuit = QuantumCircuit(qin, cr, name="Inverse_Quantum_Fourier_Transform")

# example state preparation (same as original)
for idx in range(n):
    circuit.h(qin[idx])
circuit.z(qin[2])
circuit.s(qin[1])
circuit.z(qin[0])
circuit.t(qin[0])

# apply corrected IQFT
IQFT(circuit, qin, n)
circuit.measure(qin, cr)

backend = Aer.get_backend("qasm_simulator")
result = execute(circuit, backend, shots=500).result()
counts = result.get_counts(circuit)
print(counts)
