
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile, Aer
from qiskit.circuit.library import XGate, Initialize
from math import pi

qreg = QuantumRegister(5)
creg = ClassicalRegister(5)
qc = QuantumCircuit(qreg, creg)

qc.append(XGate(), [qreg[1]])
qc.append(Initialize([(0.6675295366963846+0.7159907893058729j),
                      (0.024362866765987624-0.20289888612312826j)]), [qreg[1]])

qc.measure(qreg, creg)  # measure all qubits

simulator = Aer.get_backend("aer_simulator")

# Do not run the CommutativeInverseCancellation pass on a circuit with Initialize
# Let transpile perform optimizations instead:
compiled_circuit = transpile(qc,
                             backend=simulator,
                             optimization_level=3,
                             # If your Terra version rejects 'routing_method'/'layout_method',
                             # remove those kwargs. See version notes below.
                             routing_method="default",
                             layout_method="noise_adaptive",
                             approximation_degree=1)

# Optionally decompose the compiled circuit if you need to inspect lower-level gates:
# compiled_circuit = compiled_circuit.decompose(reps=10)

job = simulator.run(compiled_circuit, shots=10000)
result = job.result().get_counts()
print(result)
