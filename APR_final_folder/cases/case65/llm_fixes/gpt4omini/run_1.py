from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer 
from qiskit.circuit.library import XGate, Initialize 
from qiskit.transpiler import PassManager
from qiskit.transpiler.passes import CommutativeInverseCancellation 

# Create quantum and classical registers
qreg = QuantumRegister(5) 
creg = ClassicalRegister(5) 
qc = QuantumCircuit(qreg, creg) 

# Apply the X gate to qreg[1]
qc.append(XGate(), [qreg[1]])

# Define a valid initialization for a single qubit
initial_state = [0.70710678, 0.70710678]  # Example state vector for qreg[1]
qc.append(Initialize(initial_state), [qreg[1]])

# Measure all qubits
qc.measure(qreg, creg)

# Set up the simulator backend
simulator = Aer.get_backend("aer_simulator") 

# Optimize the circuit
p = PassManager(CommutativeInverseCancellation()) 
qc = p.run(qc) 

compiled_circuit = transpile(qc, backend=simulator, optimization_level=3)

# Run the simulation
job = simulator.run(compiled_circuit, shots=10000) 
result = job.result().get_counts() 
print(result)