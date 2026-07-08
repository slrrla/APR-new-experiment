from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer
from qiskit.circuit.library import Initialize
from qiskit.transpiler import PassManager
from qiskit.transpiler.passes import CommutativeInverseCancellation
from math import sqrt

qreg = QuantumRegister(5, "q")
creg = ClassicalRegister(5, "c")
qc = QuantumCircuit(qreg, creg)

# Normalize the statevector before using Initialize
a = 0.6675295366963846 + 0.7159907893058729j
b = 0.024362866765987624 - 0.20289888612312826j
norm = sqrt(abs(a)**2 + abs(b)**2)
state = [a / norm, b / norm]

# Initialize qubit 1 directly into the desired state
qc.append(Initialize(state), [qreg[1]])

# Measurements
for i in range(5):
    qc.measure(qreg[i], creg[i])

simulator = Aer.get_backend("aer_simulator")

# Optional: this pass is not needed here, but kept if you want it
p = PassManager([CommutativeInverseCancellation()])
qc = p.run(qc)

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
