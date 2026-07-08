from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error, pauli_error

# Registers and circuit
q = QuantumRegister(2, name='q')
c = ClassicalRegister(2, name='c')
qc = QuantumCircuit(q, c)

qc.h(q[0])
qc.h(q[1])
qc.cx(q[0], q[1])
qc.measure(q, c)

# Build a modern Aer noise model
noise_model = NoiseModel()

# Approximate the old single-qubit "U" noise using supported error channels.
# Old code used:
#   p_depol = 0.001
#   p_pauli = [0, 0, 0.01]   -> Z error with probability 0.01
#
# In modern Aer, attach errors to basis gates such as 'u1', 'u2', 'u3'
depol_err = depolarizing_error(0.001, 1)
pauli_z_err = pauli_error([('Z', 0.01), ('I', 0.99)])

combined_1q_error = depol_err.compose(pauli_z_err)

for gate in ['u1', 'u2', 'u3']:
    noise_model.add_all_qubit_quantum_error(combined_1q_error, gate)

# Simulator
simulator = AerSimulator(noise_model=noise_model)

# Transpile for simulator basis gates
tqc = transpile(qc, simulator)

# Run
job = simulator.run(tqc, shots=1024)
result = job.result()

print(result.get_counts())