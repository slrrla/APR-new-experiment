from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer
from qiskit.circuit.library import XGate, Initialize
from qiskit.transpiler.passes import CommutativeInverseCancellation
from qiskit.transpiler import PassManager

# Define the quantum and classical registers
qreg = QuantumRegister(5)
creg = ClassicalRegister(5)
qc = QuantumCircuit(qreg, creg)

# Append X gate
qc.append(XGate(), [qreg[1]])

# Correctly define an initial state for one qubit
initial_state_vector = [0.70710678 + 0.j, 0.70710678 + 0.j]  # Normalized state for one qubit
qc.append(Initialize(initial_state_vector), [qreg[1]])

# Measure all qubits
for i in range(5):
    qc.measure(qreg[i], creg[i])

# Set up the simulator
simulator = Aer.get_backend("aer_simulator")

# Apply operator simplifications
p = PassManager(CommutativeInverseCancellation())
qc = p.run(qc)

# Compile the circuit
compiled_circuit = transpile(qc, backend=simulator, optimization_level=3)

# Run the simulation
job = simulator.run(compiled_circuit, shots=10000)
result = job.result().get_counts()
print(result)