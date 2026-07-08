from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer
from qiskit.transpiler import PassManager
from qiskit.transpiler.passes import CollectCliffords, CommutativeInverseCancellation
from qiskit.circuit.library import iSwapGate

qreg = QuantumRegister(4, "q")
creg = ClassicalRegister(4, "c")
qc = QuantumCircuit(qreg, creg)

# Use the gate object explicitly for compatibility
qc.append(iSwapGate(), [qreg[3], qreg[1]])
qc.h(qreg[1])

# Apply passes before measurements
unitary_qc = qc.remove_final_measurements(inplace=False)

p = PassManager([
    CollectCliffords(),
    CommutativeInverseCancellation()
])
optimized_qc = p.run(unitary_qc)

# Re-add measurements
optimized_qc.add_register(creg)
optimized_qc.measure(qreg, creg)

simulator = Aer.get_backend("aer_simulator")
compiled_circuit = transpile(optimized_qc, backend=simulator)

job = simulator.run(compiled_circuit, shots=500)
result = job.result().get_counts()
print(result)
