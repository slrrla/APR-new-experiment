from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer
from qiskit.circuit.library import Initialize
from qiskit.transpiler.passes import CommutativeInverseCancellation
from qiskit.transpiler import PassManager

# Define quantum and classical registers
qreg = QuantumRegister(5)
creg = ClassicalRegister(5)
qc = QuantumCircuit(qreg, creg)

# Initialize the state of qreg[1] correctly
init_state = [(0.6675295366963846 + 0.7159907893058729j), (0.024362866765987624 - 0.20289888612312826j)]
qc.append(Initialize(init_state), [qreg[1]])

# Now apply the XGate if necessary
qc.append(XGate(), [qreg[1]])

# Measurement of qubits
qc.measure(qreg[0], creg[0]) 
qc.measure(qreg[1], creg[1]) 
qc.measure(qreg[2], creg[2]) 
qc.measure(qreg[3], creg[3]) 
qc.measure(qreg[4], creg[4]) 

# Use the Aer simulator
simulator = Aer.get_backend("aer_simulator") 

# Apply the PassManager
p = PassManager(CommutativeInverseCancellation())
qc = p.run(qc)

# Transpile the circuit
compiled_circuit = transpile(qc, backend=simulator, optimization_level=3)

# Execute the circuit
job = simulator.run(compiled_circuit, shots=10000) 
result = job.result().get_counts() 
print(result)