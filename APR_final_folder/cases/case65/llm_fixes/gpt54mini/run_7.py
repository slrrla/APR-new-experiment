from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer
from qiskit.circuit.library import Initialize

# Registers
qreg = QuantumRegister(5, "q")
creg = ClassicalRegister(5, "c")
qc = QuantumCircuit(qreg, creg)

# State to prepare on qubit 1
statevector = [
    0.6675295366963846 + 0.7159907893058729j,
    0.024362866765987624 - 0.20289888612312826j
]

# Prepare the state directly on q[1]
qc.append(Initialize(statevector), [qreg[1]])

# Measure all qubits
qc.measure(qreg, creg)

# Simulator
simulator = Aer.get_backend("aer_simulator")

# Transpile for simulator
compiled_circuit = transpile(qc, backend=simulator, optimization_level=3)

# Run
job = simulator.run(compiled_circuit, shots=10000)
result = job.result().get_counts()

print(result)