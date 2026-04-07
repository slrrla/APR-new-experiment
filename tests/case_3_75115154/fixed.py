from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit_aer import AerSimulator

qreg_q = QuantumRegister(3, 'q')
creg_c = ClassicalRegister(2, 'c')
circuit = QuantumCircuit(qreg_q, creg_c)

# Set input: A=1, B=1 → expected output: sum=0, carry=1 (i.e. "10" = 2)
circuit.x(qreg_q[0])  # A = 1
circuit.x(qreg_q[1])  # B = 1

# Addition logic
circuit.ccx(qreg_q[0], qreg_q[1], qreg_q[2])  # Carry
circuit.cx(qreg_q[0], qreg_q[1])                # Sum

# Measure
circuit.measure(qreg_q[1], creg_c[0])  # Sum bit
circuit.measure(qreg_q[2], creg_c[1])  # Carry bit

backend = AerSimulator()
result = backend.run(circuit, shots=1024).result()
counts = result.get_counts()
print(counts)  # Should be {'10': 1024} meaning 1+1=2
