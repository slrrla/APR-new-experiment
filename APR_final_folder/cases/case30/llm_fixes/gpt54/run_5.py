from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit_aer import Aer

# Initialize circuit
m_qubit = QuantumRegister(1, "m")
search_register = QuantumRegister(4, "s")
result_register = ClassicalRegister(4, "c")
ancillaries = QuantumRegister(3, "a")
circuit = QuantumCircuit(search_register, result_register, m_qubit, ancillaries)

# Put M qubit into |->
circuit.x(m_qubit[0])
circuit.h(m_qubit[0])

# Put search qubits into superposition
circuit.h(search_register)

for _ in range(2):
    # Compute S1 * !S2 * S3 into ancillaries[1]
    circuit.x(search_register[2])
    circuit.ccx(search_register[1], search_register[2], ancillaries[0])
    circuit.ccx(search_register[3], ancillaries[0], ancillaries[1])
    circuit.x(search_register[2])

    # Compute S0 * S1 into ancillaries[2]
    circuit.ccx(search_register[0], search_register[1], ancillaries[2])

    # Oracle marking
    # If implementing OR via De Morgan, only the relevant ancillas should be inverted.
    circuit.x(ancillaries[1])
    circuit.x(ancillaries[2])
    circuit.ccx(ancillaries[1], ancillaries[2], m_qubit[0])
    circuit.x(ancillaries[1])
    circuit.x(ancillaries[2])

    # Uncompute oracle workspace
    circuit.ccx(search_register[0], search_register[1], ancillaries[2])

    circuit.x(search_register[2])
    circuit.ccx(search_register[3], ancillaries[0], ancillaries[1])
    circuit.ccx(search_register[1], search_register[2], ancillaries[0])
    circuit.x(search_register[2])

    # Diffusion operator on search register
    circuit.h(search_register)
    circuit.x(search_register)

    circuit.h(search_register[3])
    circuit.mcx([search_register[0], search_register[1], search_register[2]], search_register[3])
    circuit.h(search_register[3])

    circuit.x(search_register)
    circuit.h(search_register)

circuit.measure(search_register, result_register)

# Run the circuit
backend_sim = Aer.get_backend("aer_simulator")
tcircuit = transpile(circuit, backend_sim)
job_sim = backend_sim.run(tcircuit, shots=1024)
result_sim = job_sim.result()

print(result_sim.get_counts(tcircuit))
