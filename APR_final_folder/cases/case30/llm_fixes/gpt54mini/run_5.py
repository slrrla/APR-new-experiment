from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

# Registers
search_register = QuantumRegister(4, 's')
flag = QuantumRegister(1, 'f')
ancillaries = QuantumRegister(3, 'a')
result_register = ClassicalRegister(4, 'c')

# Build circuit
circuit = QuantumCircuit(search_register, flag, ancillaries, result_register)

# Initialize flag qubit for phase kickback
circuit.x(flag)
circuit.h(flag)

# Put search qubits into uniform superposition
circuit.h(search_register)

def apply_oracle(qc):
    # Compute condition 1: S1 * !S2 * S3 into a0, then combine with S3 logic in a1
    qc.x(search_register[2])
    qc.ccx(search_register[1], search_register[2], ancillaries[0])
    qc.ccx(search_register[3], ancillaries[0], ancillaries[1])
    qc.x(search_register[2])

    # Compute condition 2: S0 * S1 into a2
    qc.ccx(search_register[0], search_register[1], ancillaries[2])

    # Flip phase using flag qubit
    qc.x(ancillaries)
    qc.ccx(ancillaries[1], ancillaries[2], flag[0])
    qc.x(ancillaries)
    qc.x(flag)

    # Uncompute ancillas
    qc.ccx(search_register[0], search_register[1], ancillaries[2])
    qc.x(search_register[2])
    qc.ccx(search_register[3], ancillaries[0], ancillaries[1])
    qc.ccx(search_register[1], search_register[2], ancillaries[0])
    qc.x(search_register[2])

def apply_diffusion(qc):
    # Standard diffusion operator on 4 qubits
    qc.h(search_register)
    qc.x(search_register)

    # Multi-controlled Z using Hadamard on one qubit and a 3-controlled X pattern
    qc.h(search_register[3])
    qc.ccx(search_register[0], search_register[1], ancillaries[0])
    qc.ccx(search_register[2], ancillaries[0], ancillaries[1])
    qc.ccx(search_register[3], ancillaries[1], flag[0])
    qc.h(search_register[3])

    qc.x(search_register)
    qc.h(search_register)

# Grover iterations
for _ in range(2):
    apply_oracle(circuit)
    apply_diffusion(circuit)

# Measure search register
circuit.measure(search_register, result_register)

# Simulate
backend_sim = Aer.get_backend('qasm_simulator')
job_sim = execute(circuit, backend_sim, shots=1024)
result_sim = job_sim.result()

print(result_sim.get_counts(circuit))
