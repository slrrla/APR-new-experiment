from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit_aer import Aer

# Registers
search_register = QuantumRegister(4, name="s")
ancillaries = QuantumRegister(3, name="a")
result_register = ClassicalRegister(4, name="c")

circuit = QuantumCircuit(search_register, ancillaries, result_register)

# Prepare uniform superposition over search space
circuit.h(search_register)

# Grover iterations
for _ in range(2):
    # --- Oracle for: (s0 & s1) OR (s1 & ~s2 & s3) ---
    # Compute term1 = s0 & s1 into a[2]
    circuit.ccx(search_register[0], search_register[1], ancillaries[2])

    # Compute term2 = s1 & ~s2 & s3 into a[1]
    circuit.x(search_register[2])
    circuit.ccx(search_register[1], search_register[2], ancillaries[0])
    circuit.ccx(search_register[3], ancillaries[0], ancillaries[1])
    circuit.x(search_register[2])

    # Combine terms and flip phase on the marked states using phase kickback
    # Use a phase ancilla prepared in |-> via X then H
    phase = QuantumRegister(1, name="m")
    oracle = QuantumCircuit(search_register, ancillaries, phase, name="oracle")
    oracle.x(phase[0])
    oracle.h(phase[0])

    # Rebuild the oracle in the actual circuit context
    circuit.add_register(phase)
    circuit.x(phase[0])
    circuit.h(phase[0])

    circuit.x(ancillaries)
    circuit.ccx(ancillaries[1], ancillaries[2], phase[0])
    circuit.x(ancillaries)
    circuit.x(phase[0])

    # Uncompute ancillas reversibly
    circuit.ccx(search_register[3], ancillaries[0], ancillaries[1])
    circuit.ccx(search_register[1], search_register[2], ancillaries[0])
    circuit.x(search_register[2])
    circuit.ccx(search_register[0], search_register[1], ancillaries[2])

    # --- Diffusion operator on search register ---
    circuit.h(search_register)
    circuit.x(search_register)

    # Multi-controlled Z via H on last qubit + MCX + H
    circuit.h(search_register[3])
    circuit.mcx([search_register[0], search_register[1], search_register[2]], search_register[3])
    circuit.h(search_register[3])

    circuit.x(search_register)
    circuit.h(search_register)

# Measure search register
circuit.measure(search_register, result_register)

# Run simulation
backend = Aer.get_backend("aer_simulator")
job = backend.run(circuit, shots=1024)
result = job.result()

print(result.get_counts(circuit))