
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer
from qiskit.circuit.library import XGate, Initialize
from math import pi

qreg = QuantumRegister(5)
creg = ClassicalRegister(5)
qc = QuantumCircuit(qreg, creg)

qc.append(XGate(), [qreg[1]])
qc.append(Initialize([(0.6675295366963846+0.7159907893058729j),
                      (0.024362866765987624-0.20289888612312826j)]), [qreg[1]])

# measure all qubits
qc.measure(range(5), range(5))

simulator = Aer.get_backend("aer_simulator")

# Remove the incompatible custom pass — use transpile's built-in optimizations
compiled_circuit = transpile(qc, backend=simulator, optimization_level=3)

# If you want a decomposed view, decompose the compiled circuit (not the original qc)
decomposed_view = compiled_circuit.decompose(reps=10)

job = simulator.run(compiled_circuit, shots=10000)
result = job.result().get_counts()
print(result)
