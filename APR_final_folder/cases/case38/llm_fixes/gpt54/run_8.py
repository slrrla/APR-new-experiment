from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

# Build circuit
qc = QuantumCircuit(2)
qc.save_statevector(label="init")      # Initial state
qc.h(0)
qc.save_statevector(label="after_h")   # After Hadamard
qc.cx(0, 1)
qc.save_statevector(label="final")     # After CNOT

# Use AerSimulator
sim = AerSimulator()
tqc = transpile(qc, sim)
result = sim.run(tqc).result()

# Access all saved statevectors
data = result.data(0)
sv_init = data["init"]
sv_after_h = data["after_h"]
sv_final = data["final"]

print("Initial statevector:", sv_init)
print("After H:", sv_after_h)
print("Final statevector:", sv_final)