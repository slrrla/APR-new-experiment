from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit_aer import Aer

# Registers
search_register = QuantumRegister(4, "s")
phase_qubit = QuantumRegister(1, "phase")
work = QuantumRegister(3, "work")
result_register = ClassicalRegister(4, "c")

circuit = QuantumCircuit(search_register, phase_qubit, work, result_register)

# Prepare phase kickback qubit in |-> = (|0> - |1>)/sqrt(2)
circuit.x(phase_qubit[0])
circuit.h(phase_qubit[0])

# Put search register into uniform superposition
circuit.h(search_register)

def oracle(qc):
    # Compute term1 = S1 AND (NOT S2) AND S3 into work[1]
    qc.x(search_register[2])
    qc.ccx(search_register[1], search_register[2], work[0])
    qc.ccx(search_register[3], work[0], work[1])
    qc.x(search_register[2])

    # Compute term2 = S0 AND S1 into work[2]
    qc.ccx(search_register[0], search_register[1], work[2])

    # OR the two terms into phase qubit via phase kickback
    # Here we use the fact that the phase qubit is in |->, so X on it induces a phase flip.
    qc.ccx(work[1], work[2], phase_qubit[0])

    # Uncompute term2
    qc.ccx(search_register[0], search_register[1], work[2])

    # Uncompute term1
    qc.x(search_register[2])
    qc.ccx(search_register[3], work[0], work[1])
    qc.ccx(search_register[1], search_register[2], work[0])
    qc.x(search_register[2])

def diffusion(qc):
    # Standard diffusion operator on the 4-qubit search register
    qc.h(search_register)
    qc.x(search_register)

    # Multi-controlled phase flip on |1111>
    qc.h(search_register[3])
    qc.mcx([search_register[0], search_register[1], search_register[2]], search_register[3])
    qc.h(search_register[3])

    qc.x(search_register)
    qc.h(search_register)

# Grover iterations
for _ in range(2):
    oracle(circuit)
    diffusion(circuit)

# Measure search register
circuit.measure(search_register, result_register)

# Simulate
backend_sim = Aer.get_backend("qasm_simulator")
job = backend_sim.run(circuit, shots=1024)
result = job.result()

print(result.get_counts(circuit))