from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer
from qiskit.circuit.library import XGate, Initialize
from qiskit.transpiler.passes import CommutativeInverseCancellation
from qiskit.transpiler import PassManager

# Create quantum and classical registers
qreg = QuantumRegister(5)
creg = ClassicalRegister(5)
qc = QuantumCircuit(qreg, creg)

# Apply X gate to qubit 1
qc.append(XGate(), [qreg[1]])

# Correctly initialize the state of qubit 1
initial_state = [0.6675295366963846 + 0.7159907893058729j, 0.024362866765987624 - 0.20289888612312826j]
qc.append(Initialize(initial_state), [qreg[1]])

# Measure all qubits
for i in range(5):
    qc.measure(qreg[i], creg[i])

# Get the simulator backend
simulator = Aer.get_backend("aer_simulator")

# Apply commutative inverse cancellation
p = PassManager(CommutativeInverseCancellation())
qc = p.run(qc)

# Decompose first, then transpile
qc = qc.decompose(reps=10)
compiled_circuit = transpile(qc, backend=simulator, optimization_level=3, routing_method="default", layout_method="noise_adaptive", approximation_degree=1)

# Run the simulation
job = simulator.run(compiled_circuit, shots=10000)
result = job.result().get_counts()
print(result)