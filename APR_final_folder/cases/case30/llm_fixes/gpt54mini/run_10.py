from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit_aer import Aer

# Registers
search_register = QuantumRegister(4, "s")
ancillaries = QuantumRegister(3, "anc")
result_register = ClassicalRegister(4, "c")

circuit = QuantumCircuit(search_register, ancillaries, result_register)

# Initialize search register in uniform superposition
circuit.h(search_register)

def oracle(circ):
    # Mark states satisfying:
    # (s0 & s1) OR (s1 & ~s2 & s3)
    # Implement as a phase flip using an ancilla workspace.

    # --- term 1: s0 & s1 -> anc2
    circ.ccx(search_register[0], search_register[1], ancillaries[2])

    # --- term 2: s1 & ~s2 & s3 -> anc0 -> anc1
    circ.x(search_register[2])
    circ.ccx(search_register[1], search_register[2], ancillaries[0])
    circ.ccx(search_register[3], ancillaries[0], ancillaries[1])
    circ.x(search_register[2])

    # Phase flip on the OR of the two terms:
    # Use De Morgan style: flip ancillas, then use multi-controlled phase via a CCX into a target ancilla.
    # Here we use anc0 as a temporary target qubit in |->-like phase kickback style by toggling it
    # through a controlled-X chain and then uncomputing.
    circ.x(ancillaries)
    circ.ccx(ancillaries[1], ancillaries[2], ancillaries[0])
    circ.x(ancillaries)

    # Uncompute all work qubits
    circ.x(search_register[2])
    circ.ccx(search_register[3], ancillaries[0], ancillaries[1])
    circ.ccx(search_register[1], search_register[2], ancillaries[0])
    circ.x(search_register[2])
    circ.ccx(search_register[0], search_register[1], ancillaries[2])

def diffuser(circ):
    # Standard Grover diffuser on search register
    circ.h(search_register)
    circ.x(search_register)

    # Multi-controlled Z via H on last qubit + CCX chain
    circ.h(search_register[3])
    circ.ccx(search_register[0], search_register[1], ancillaries[0])
    circ.ccx(search_register[2], ancillaries[0], ancillaries[1])
    circ.ccx(search_register[3], ancillaries[1], ancillaries[2])
    circ.h(search_register[3])

    circ.x(search_register)
    circ.h(search_register)

    # Uncompute ancillas explicitly
    circ.reset(ancillaries)

# Grover iterations
for _ in range(2):
    oracle(circuit)
    diffuser(circuit)

# Measure search register
circuit.measure(search_register, result_register)

# Run simulation
backend_sim = Aer.get_backend("qasm_simulator")
job_sim = backend_sim.run(circuit, shots=1024)
result_sim = job_sim.result()

print(result_sim.get_counts(circuit))