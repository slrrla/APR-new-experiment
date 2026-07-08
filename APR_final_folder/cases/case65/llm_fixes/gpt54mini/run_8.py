from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer
from qiskit.circuit.library import Initialize

# Registers
qreg = QuantumRegister(5, "q")
creg = ClassicalRegister(5, "c")
qc = QuantumCircuit(qreg, creg)

# Target state for qubit 1 (must be normalized)
state = [
    0.6675295366963846 + 0.7159907893058729j,
    0.024362866765987624 - 0.20289888612312826j,
]

# State preparation overwrites the qubit state, so the preceding X is unnecessary
qc.append(Initialize(state), [qreg[1]])

# Measurements
for i in range(5):
    qc.measure(qreg[i], creg[i])

simulator = Aer.get_backend("aer_simulator")

# Decompose before transpilation if you want the optimizer to see the underlying gates
qc = qc.decompose(reps=10)

compiled_circuit = transpile(
    qc,
    backend=simulator,
    optimization_level=3,
    routing_method="default",
    layout_method="noise_adaptive",
    approximation_degree=1,
)

job = simulator.run(compiled_circuit, shots=10000)
result = job.result().get_counts()
print(result)