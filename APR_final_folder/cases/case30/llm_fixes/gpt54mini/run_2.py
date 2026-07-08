from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit import transpile

# Registers
search_register = QuantumRegister(4, "s")
flag = QuantumRegister(1, "f")
ancillaries = QuantumRegister(3, "a")
result_register = ClassicalRegister(4, "c")

circuit = QuantumCircuit(search_register, flag, ancillaries, result_register)

# Prepare the phase flag qubit in |-> = (|0> - |1>)/sqrt(2)
circuit.x(flag[0])
circuit.h(flag[0])

# Put search register into uniform superposition
circuit.h(search_register)

def oracle(circ):
    # Mark states satisfying:
    # (s0 & s1) OR (s1 & ~s2 & s3)

    # term1 = s1 & ~s2 & s3 -> ancillaries[0]
    circ.x(search_register[2])
    circ.ccx(search_register[1], search_register[2], ancillaries[0])
    circ.ccx(search_register[3], ancillaries[0], ancillaries[1])
    circ.x(search_register[2])

    # term2 = s0 & s1 -> ancillaries[2]
    circ.ccx(search_register[0], search_register[1], ancillaries[2])

    # If either term is true, flip the phase flag
    circ.x(ancillaries)
    circ.ccx(ancillaries[1], ancillaries[2], flag[0])
    circ.x(ancillaries)

    # Uncompute ancillas
    circ.ccx(search_register[0], search_register[1], ancillaries[2])
    circ.x(search_register[2])
    circ.ccx(search_register[3], ancillaries[0], ancillaries[1])
    circ.ccx(search_register[1], search_register[2], ancillaries[0])
    circ.x(search_register[2])

def diffusion(circ):
    circ.h(search_register)
    circ.x(search_register)

    # Multi-controlled phase flip on |0000> using the flag qubit as phase kickback target
    circ.h(flag[0])
    circ.mcx(search_register, flag[0])
    circ.h(flag[0])

    circ.x(search_register)
    circ.h(search_register)

# Grover iterations
for _ in range(2):
    oracle(circuit)
    diffusion(circuit)

# Measure search register
circuit.measure(search_register, result_register)

# Simulate
backend = AerSimulator()
tqc = transpile(circuit, backend)
job = backend.run(tqc, shots=1024)
counts = job.result().get_counts()

print(counts)
