from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit_aer import Aer

# Registers
m_qubit = QuantumRegister(1, "m")
search_register = QuantumRegister(4, "s")
ancillaries = QuantumRegister(3, "a")
result_register = ClassicalRegister(4, "c")

circuit = QuantumCircuit(search_register, result_register, m_qubit, ancillaries)

# Prepare phase ancilla in |->
circuit.x(m_qubit[0])
circuit.h(m_qubit[0])

# Put search qubits into uniform superposition
circuit.h(search_register)

def oracle(qc):
    # Compute term1 = S1 * !S2 * S3 into a[1]
    qc.x(search_register[2])
    qc.ccx(search_register[1], search_register[2], ancillaries[0])
    qc.ccx(search_register[3], ancillaries[0], ancillaries[1])
    qc.x(search_register[2])

    # Compute term2 = S0 * S1 into a[2]
    qc.ccx(search_register[0], search_register[1], ancillaries[2])

    # Mark states satisfying term1 OR term2
    # Flip phase ancilla when either condition is true
    qc.x(ancillaries[1])
    qc.x(ancillaries[2])
    qc.ccx(ancillaries[1], ancillaries[2], m_qubit[0])
    qc.x(ancillaries[1])
    qc.x(ancillaries[2])
    qc.x(m_qubit[0])

    # Uncompute term2
    qc.ccx(search_register[0], search_register[1], ancillaries[2])

    # Uncompute term1
    qc.x(search_register[2])
    qc.ccx(search_register[3], ancillaries[0], ancillaries[1])
    qc.ccx(search_register[1], search_register[2], ancillaries[0])
    qc.x(search_register[2])

def diffusion(qc):
    qc.h(search_register)
    qc.x(search_register)

    # Multi-controlled phase flip on |0000>
    qc.h(search_register[3])
    qc.ccx(search_register[0], search_register[1], ancillaries[0])
    qc.ccx(search_register[2], ancillaries[0], ancillaries[1])
    qc.ccx(ancillaries[1], search_register[3], m_qubit[0])
    qc.ccx(search_register[2], ancillaries[0], ancillaries[1])
    qc.ccx(search_register[0], search_register[1], ancillaries[0])
    qc.h(search_register[3])

    qc.x(search_register)
    qc.h(search_register)

# Two Grover iterations
for _ in range(2):
    oracle(circuit)
    diffusion(circuit)

# Measure
circuit.measure(search_register, result_register)

# Run
backend = Aer.get_backend("aer_simulator")
compiled = transpile(circuit, backend)
job = backend.run(compiled, shots=1024)
result = job.result()

print(result.get_counts())
