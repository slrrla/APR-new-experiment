
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile, Aer
from qiskit.circuit.library import XGate
from qiskit.providers.aer import AerSimulator

qreg = QuantumRegister(5)
creg = ClassicalRegister(5)
qc = QuantumCircuit(qreg, creg)

# apply X, then initialize (initialize will reset the target qubit appropriately)
qc.x(qreg[1])
qc.initialize([0.6675295366963846+0.7159907893058729j,
               0.024362866765987624-0.20289888612312826j], qreg[1])

qc.measure(qreg, creg)

# Use AerSimulator (or Aer.get_backend if your version supports it)
simulator = AerSimulator()   # or: simulator = Aer.get_backend("aer_simulator")

# Transpile with supported args only
compiled_circuit = transpile(qc, backend=simulator, optimization_level=3)

# Run the compiled circuit
job = simulator.run(compiled_circuit, shots=10000)
result = job.result()
counts = result.get_counts()
print(counts)
