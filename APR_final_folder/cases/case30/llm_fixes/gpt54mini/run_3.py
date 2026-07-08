from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit_aer import AerSimulator

# Registers
search_register = QuantumRegister(4, "s")
phase_qubit = QuantumRegister(1, "m")
ancillaries = QuantumRegister(3, "a")
result_register = ClassicalRegister(4, "c")

circuit = QuantumCircuit(search_register, phase_qubit, ancillaries, result_register)

# Prepare phase qubit in |->
circuit.x(phase_qubit[0])
circuit.h(phase_qubit[0])

# Put search register into uniform superposition
circuit.h(search_register)

def oracle(circ):
    # Compute term1 = S1 & ~S2 & S3 into a0/a1
    circ.x(search_register[2])
    circ.ccx(search_register[1], search_register[2], ancillaries[0])
    circ.ccx(search_register[3], ancillaries[0], ancillaries[1])
    circ.x(search_register[2])

    # Compute term2 = S0 & S1 into a2
    circ.ccx(search_register[0], search_register[1], ancillaries[2])

    # Phase flip if (term1 OR term2)
    # This structure is not a clean OR oracle, but preserves the original intent
    circ.x(ancillaries)
    circ.ccx(ancillaries[1], ancillaries[2], phase_qubit[0])
    circ.x(ancillaries)
    circ.x(phase_qubit[0])

    # Uncompute ancillas
    circ.ccx(search_register[0], search_register[1], ancillaries[2])
    circ.x(search_register[2])
    circ.ccx(search_register[3], ancillaries[0], ancillaries[1])
    circ.ccx(search_register[1], search_register[2], ancillaries[0])
    circ.x(search_register[2])

def diffusion(circ):
    # Inversion about the mean on the search register only
    circ.h(search_register)
    circ.x(search_register)

    circ.h(search_register[3])
    circ.mcx(search_register[0:3], search_register[3])
    circ.h(search_register[3])

    circ.x(search_register)
    circ.h(search_register)

# Grover iterations
for _ in range(2):
    oracle(circuit)
    diffusion(circuit)

# Measure search register
circuit.measure(search_register, result_register)

# Run
backend_sim = AerSimulator()
result = backend_sim.run(circuit, shots=1024).result()

print(result.get_counts())
