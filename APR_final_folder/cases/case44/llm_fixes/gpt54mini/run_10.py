from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error

# Build Bell-state circuit
q = QuantumRegister(2, name='q')
c = ClassicalRegister(2, name='c')
qc = QuantumCircuit(q, c)

qc.h(q[0])
qc.h(q[1])
qc.cx(q[0], q[1])
qc.measure(q, c)

# Create a simple noise model
noise_model = NoiseModel()

# Example: add depolarizing noise to single-qubit and two-qubit gates
# Adjust probabilities as needed
u1_error = depolarizing_error(0.001, 1)
cx_error = depolarizing_error(0.01, 2)

noise_model.add_all_qubit_quantum_error(u1_error, ['h'])
noise_model.add_all_qubit_quantum_error(cx_error, ['cx'])

# Use Aer simulator
simulator = AerSimulator(noise_model=noise_model)

# Transpile for the simulator and run
tqc = transpile(qc, simulator)
result = simulator.run(tqc, shots=1024).result()

print(result.get_counts())