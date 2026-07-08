from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer
from qiskit.circuit.library import Initialize
from qiskit.transpiler import PassManager
from qiskit.transpiler.passes import CommutativeInverseCancellation

# Registers
qreg = QuantumRegister(5, "q")
creg = ClassicalRegister(5, "c")
qc = QuantumCircuit(qreg, creg)

# Initialize qubit 1 directly.
# The prior X gate was redundant because Initialize resets/prepares the qubit state.
qc.append(
    Initialize([
        0.6675295366963846 + 0.7159907893058729j,
        0.024362866765987624 - 0.20289888612312826j
    ]),
    [qreg[1]]
)

# Measurements
qc.measure(qreg, creg)

# Simulator
simulator = Aer.get_backend("aer_simulator")

# Optional pass manager
pm = PassManager([CommutativeInverseCancellation()])
qc_optimized = pm.run(qc)

# If you want decomposition, do it before transpile and then transpile that circuit
qc_decomposed = qc_optimized.decompose(reps=10)

compiled_circuit = transpile(
    qc_decomposed,
    backend=simulator,
    optimization_level=3
)

job = simulator.run(compiled_circuit, shots=10000)
result = job.result().get_counts()
print(result)