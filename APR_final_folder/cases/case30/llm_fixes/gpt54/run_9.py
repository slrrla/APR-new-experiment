circuit.x(ancillaries)
    circuit.ccx(ancillaries[1], ancillaries[2], m_qubit[0])
    circuit.x(ancillaries)
    circuit.x(m_qubit)
    

from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit_aer import Aer


def mark_state(qc, qubits, bitstring, ancilla):
    """
    Apply a phase flip to the computational basis state given by bitstring.
    bitstring is ordered as q3 q2 q1 q0 for readability in counts output.
    """
    # Convert target state into |1111> by X on 0-bits
    for i, b in enumerate(reversed(bitstring)):  # map q0..q3
        if b == '0':
            qc.x(qubits[i])

    # Multi-controlled Z via H-CCX-H using ancilla-free 3 controls + target
    qc.h(qubits[3])
    qc.mcx([qubits[0], qubits[1], qubits[2]], qubits[3], mode='noancilla')
    qc.h(qubits[3])

    # Undo X mapping
    for i, b in enumerate(reversed(bitstring)):
        if b == '0':
            qc.x(qubits[i])


def oracle(qc, search_register):
    """
    Mark states satisfying:
        (S0 AND S1) OR (S1 AND NOT S2 AND S3)

    Marked bitstrings (q3 q2 q1 q0):
        1100, 1101, 1110, 1111, 0101
    """
    marked_states = ["1100", "1101", "1110", "1111", "0101"]
    for state in marked_states:
        mark_state(qc, search_register, state, None)


def diffuser(qc, search_register):
    """Standard 4-qubit Grover diffuser."""
    qc.h(search_register)
    qc.x(search_register)

    qc.h(search_register[3])
    qc.mcx([search_register[0], search_register[1], search_register[2]],
           search_register[3], mode='noancilla')
    qc.h(search_register[3])

    qc.x(search_register)
    qc.h(search_register)


# Registers
search_register = QuantumRegister(4, "s")
result_register = ClassicalRegister(4, "c")

circuit = QuantumCircuit(search_register, result_register)

# Initialize equal superposition
circuit.h(search_register)

# Number of Grover iterations for N=16, M=5 is about pi/4*sqrt(16/5) ~ 1.4
# Use 1 iteration (2 tends to overshoot here)
num_iterations = 1

for _ in range(num_iterations):
    oracle(circuit, search_register)
    diffuser(circuit, search_register)

# Measure
circuit.measure(search_register, result_register)

# Simulate
backend_sim = Aer.get_backend("qasm_simulator")
job_sim = backend_sim.run(circuit, shots=1024)
result_sim = job_sim.result()

print(result_sim.get_counts(circuit))


    from qiskit_aer import Aer
    

    from qiskit import Aer
    

    from qiskit import execute
    job = execute(circuit, backend, shots=1024)
    

    job = backend.run(circuit, shots=1024)
    

    qc.mcx(controls, target)