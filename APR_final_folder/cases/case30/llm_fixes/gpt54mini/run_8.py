from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit_aer import Aer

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

def oracle(qc):
    # Compute f(s) = (s0 & s1) OR (s1 & ~s2 & s3)
    qc.x(search_register[2])
    qc.ccx(search_register[1], search_register[2], ancillaries[0])
    qc.ccx(search_register[3], ancillaries[0], ancillaries[1])
    qc.x(search_register[2])

    qc.ccx(search_register[0], search_register[1], ancillaries[2])

    # Phase kickback onto phase qubit
    qc.x(ancillaries)
    qc.ccx(ancillaries[1], ancillaries[2], phase_qubit[0])
    qc.x(ancillaries)

    # Uncompute ancillas (reverse of compute)
    qc.ccx(search_register[0], search_register[1], ancillaries[2])

    qc.x(search_register[2])
    qc.ccx(search_register[3], ancillaries[0], ancillaries[1])
    qc.ccx(search_register[1], search_register[2], ancillaries[0])
    qc.x(search_register[2])

def diffuser(qc):
    qc.h(search_register)
    qc.x(search_register)

    # Multi-controlled Z via phase qubit as target
    qc.h(phase_qubit[0])
    qc.ccx(search_register[0], search_register[1], ancillaries[0])
    qc.ccx(search_register[2], ancillaries[0], ancillaries[1])
    qc.ccx(search_register[3], ancillaries[1], phase_qubit[0])
    qc.ccx(search_register[2], ancillaries[0], ancillaries[1])
    qc.ccx(search_register[0], search_register[1], ancillaries[0])
    qc.h(phase_qubit[0])

    qc.x(search_register)
    qc.h(search_register)

# Grover iterations
for _ in range(2):
    oracle(circuit)
    diffuser(circuit)

# Measure search register
circuit.measure(search_register, result_register)

backend_sim = Aer.get_backend("qasm_simulator")
job_sim = backend_sim.run(circuit, shots=1024)
result_sim = job_sim.result()

print(result_sim.get_counts(circuit))