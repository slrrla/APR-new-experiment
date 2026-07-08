from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit_aer import Aer

# Initialize circuit
m_qubit = QuantumRegister(1, name="m")
search_register = QuantumRegister(4, name="s")
result_register = ClassicalRegister(4, name="c")
ancillaries = QuantumRegister(3, name="a")

circuit = QuantumCircuit(search_register, result_register, m_qubit, ancillaries)

# Put M qubit into superposition
circuit.x(m_qubit[0])
circuit.h(m_qubit[0])

# Put search qubits into superposition
circuit.h(search_register)

for _ in range(2):
    # Encode S1 * !S2 * S3
    circuit.x(search_register[2])
    circuit.ccx(search_register[1], search_register[2], ancillaries[0])
    circuit.ccx(search_register[3], ancillaries[0], ancillaries[1])
    circuit.x(search_register[2])

    # Encode S0 * S1
    circuit.ccx(search_register[0], search_register[1], ancillaries[2])

    # Oracle: ((S0 * S1) + (S1 * !S2 * S3))
    circuit.x(ancillaries)
    circuit.ccx(ancillaries[1], ancillaries[2], m_qubit[0])
    circuit.x(ancillaries)
    circuit.x(m_qubit[0])

    # Reset ancillaries one qubit at a time
    for q in ancillaries:
        circuit.reset(q)

    # Diffusion / rotation about the average
    circuit.h(search_register)
    circuit.x(search_register)

    circuit.ccx(search_register[0], search_register[1], ancillaries[0])
    circuit.ccx(search_register[2], ancillaries[0], ancillaries[1])
    circuit.ccx(search_register[3], ancillaries[1], m_qubit[0])

    circuit.x(search_register)
    circuit.x(m_qubit[0])
    circuit.h(search_register)

    # Reset ancillaries one qubit at a time
    for q in ancillaries:
        circuit.reset(q)

circuit.measure(search_register, result_register)

# Run the circuit
backend_sim = Aer.get_backend("qasm_simulator")
job_sim = backend_sim.run(circuit, shots=1024)
result_sim = job_sim.result()

print(result_sim.get_counts(circuit))