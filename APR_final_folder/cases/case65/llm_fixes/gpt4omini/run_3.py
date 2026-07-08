from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer 
from qiskit.circuit.library import X, Initialize 
from qiskit.transpiler.passes import CommutativeInverseCancellation
from qiskit.transpiler import PassManager
from math import pi 

# Define quantum and classical registers
qreg = QuantumRegister(5) 
creg = ClassicalRegister(5) 
qc = QuantumCircuit(qreg, creg) 

# Apply X gate
qc.append(X(), [qreg[1]])

# Initialize state (make sure the state is normalized)
state_vector = [(0.6675295366963846 + 0.7159907893058729j), (0.024362866765987624 - 0.20289888612312826j)]
qc.append(Initialize(state_vector, normalize=True), [qreg[1]])

# Measure all qubits
qc.measure(qreg, creg)

# Use the Aer simulator
simulator = Aer.get_backend("aer_simulator") 

# Apply passes
p = PassManager(CommutativeInverseCancellation()) 
qc = p.run(qc) 

# Transpile the circuit
compiled_circuit = transpile(qc, backend=simulator, optimization_level=3)

# Run the simulation
job = simulator.run(compiled_circuit, shots=10000) 
result = job.result().get_counts() 
print(result)