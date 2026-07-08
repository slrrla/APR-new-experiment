from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer 
from qiskit.circuit.library import Initialize 
from qiskit.transpiler.passes import CommutativeInverseCancellation 
from qiskit.transpiler import PassManager
from math import pi 

qreg = QuantumRegister(5) 
creg = ClassicalRegister(5) 
qc = QuantumCircuit(qreg, creg) 

# Initialize qreg[1] with a valid state
initialization_vector = [(0.6675295366963846 + 0.7159907893058729j), (0.024362866765987624 - 0.20289888612312826j)]
qc.append(Initialize(initialization_vector), [qreg[1]])

# Measure only the qubits that have been initialized or manipulated
qc.measure(qreg[1], creg[1]) 
qc.measure(qreg[0], creg[0])  # Optional, but assuming qreg[0] is initialized elsewhere
# Removed measurements for qreg[2], qreg[3], qreg[4] as they are not initialized

simulator = Aer.get_backend("aer_simulator") 

p = PassManager(CommutativeInverseCancellation()) 
qc = p.run(qc) 

compiled_circuit = transpile(qc, backend=simulator, optimization_level=3) 

# Decomposition is usually not needed for simulation
job = simulator.run(compiled_circuit, shots=10000) 
result = job.result().get_counts() 
print(result)