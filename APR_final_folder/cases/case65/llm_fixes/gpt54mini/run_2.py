from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer
from qiskit.circuit.library import Initialize
from qiskit.transpiler import PassManager

qreg = QuantumRegister(5)
creg = ClassicalRegister(5)
qc = QuantumCircuit(qreg, creg)

# Prepare q1 in the desired state
qc.append(
    Initialize([
        0.6675295366963846 + 0.7159907893058729j,
        0.024362866765987624 - 0.20289888612312826j
    ]),
    [qreg[1]]
)

# Measure all qubits
for i in range(5):
    qc.measure(qreg[i], creg[i])

simulator = Aer.get_backend("aer_simulator")

# If you want decomposition, do it before transpile
qc = qc.decompose(reps=10)

# Avoid cancellation passes that may not be appropriate for Initialize/reset-based circuits
compiled_circuit = transpile(
    qc,
    backend=simulator,
    optimization_level=3,
    routing_method="default",
    layout_method="noise_adaptive",
    approximation_degree=1
)

job = simulator.run(compiled_circuit, shots=10000)
result = job.result().get_counts()
print(result)
