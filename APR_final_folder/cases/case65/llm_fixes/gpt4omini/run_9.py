from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer
from qiskit.circuit.library import XGate, Initialize
from qiskit.transpiler.passes import CommutativeInverseCancellation
from qiskit.transpiler import PassManager
from math import sqrt

# Define the quantum and classical registers
qreg = QuantumRegister(5)
creg = ClassicalRegister(5)
qc = QuantumCircuit(qreg, creg)

# Apply XGate to qubit 1
qc.append(XGate(), [qreg[1]])

# Normalize the state vector for initialization
state_vector = [0.6675295366963846, 0.7159907893058729]
norm = sqrt(sum(abs(x)**2 for x in state_vector))
normalized_state_vector = [x / norm for x in state_vector]

# Initialize qubit 1 with the normalized state vector
qc.append(Initialize(normalized_state_vector), [qreg[1]])

# Measure all qubits
qc.measure(qreg[0], creg[0])
qc.measure(qreg[1], creg[1])
qc.measure(qreg[2], creg[2])
qc.measure(qreg[3], creg[3])
qc.measure(qreg[4], creg[4])

# Setup the simulator
simulator = Aer.get_backend("aer_simulator")

# Apply pass manager
p = PassManager(CommutativeInverseCancellation())
qc = p.run(qc)

# Transpile the circuit
compiled_circuit = transpile(qc, backend=simulator, optimization_level=3, routing_method="default", layout_method="noise_adaptive", approximation_degree=1)

# Decompose the circuit
qc = compiled_circuit.decompose(reps=10)

# Execute the simulation
job = simulator.run(compiled_circuit, shots=10000)
result = job.result().get_counts()
print(result)