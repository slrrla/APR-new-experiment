from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit_aer import AerSimulator

# Registers
search_register = QuantumRegister(4, name="s")
flag = QuantumRegister(1, name="m")
ancillaries = QuantumRegister(3, name="a")
result_register = ClassicalRegister(4, name="c")

circuit = QuantumCircuit(search_register, flag, ancillaries, result_register)

# Initialize flag qubit in |-> for phase kickback
circuit.x(flag[0])
circuit.h(flag[0])

# Initialize search register in uniform superposition
circuit.h(search_register)

def oracle(circ):
    # Mark states satisfying (s0 & s1) OR (s1 & ~s2 & s3)

    # Compute term: s1 & ~s2 & s3 into a[1]
    circ.x(search_register[2])
    circ.ccx(search_register[1], search_register[2], ancillaries[0])
    circ.ccx(search_register[3], ancillaries[0], ancillaries[1])
    circ.x(search_register[2])

    # Compute term: s0 & s1 into a[2]
    circ.ccx(search_register[0], search_register[1], ancillaries[2])

    # Oracle: flip flag if either term is true
    circ.x(ancillaries)
    circ.ccx(ancillaries[1], ancillaries[2], flag[0])
    circ.x(ancillaries)
    circ.x(flag[0])

    # Uncompute ancillaries
    circ.ccx(search_register[0], search_register[1], ancillaries[2])

    circ.x(search_register[2])
    circ.ccx(search_register[3], ancillaries[0], ancillaries[1])
    circ.ccx(search_register[1], search_register[2], ancillaries[0])
    circ.x(search_register[2])

def diffuser(circ):
    # Standard 4-qubit Grover diffusion operator
    circ.h(search_register)
    circ.x(search_register)

    circ.h(search_register[3])
    circ.ccx(search_register[0], search_register[1], ancillaries[0])
    circ.ccx(search_register[2], ancillaries[0], ancillaries[1])
    circ.ccx(search_register[3], ancillaries[1], flag[0])
    circ.h(search_register[3])

    circ.x(search_register)
    circ.h(search_register)

# Grover iterations
for _ in range(2):
    oracle(circuit)
    diffuser(circuit)

# Measure search register
circuit.measure(search_register, result_register)

# Simulate
backend = AerSimulator()
compiled = transpile(circuit, backend)
job = backend.run(compiled, shots=1024)
result = job.result()

print(result.get_counts())
