from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer 
from qiskit.circuit.library import Initialize 
from qiskit.transpiler.passes import CommutativeInverseCancellation 
from qiskit.transpiler import PassManager
from math import pi 
import numpy as np

qreg = QuantumRegister(5) 
creg = ClassicalRegister(5) 
qc = QuantumCircuit(qreg, creg) 

# Initialize qreg[1] to |0⟩ before applying XGate
qc.initialize([1, 0], qreg[1])  # Ensure qreg[1] starts in |0⟩
qc.append(XGate(), [qreg[1]])

# Normalize the state vector for initialization
initial_state = np.array([(0.6675295366963846 + 0.7159907893058729j), 
                           (0.024362866765987624 - 0.20289888612312826j)])
normalized_state = initial_state / np.linalg.norm(initial_state)  # Normalize the state

qc.append(Initialize(normalized_state), [qreg[1]])

qc.measure(qreg[0], creg[0]) 
qc.measure(qreg[1], creg[1]) 
qc.measure(qreg[2], creg[2]) 
qc.measure(qreg[3], creg[3]) 
qc.measure(qreg[4], creg[4]) 

simulator = Aer.get_backend("aer_simulator") 

p = PassManager(CommutativeInverseCancellation()) 
qc = p.run(qc) 

compiled_circuit = transpile(qc, backend=simulator, optimization_level=3, routing_method="default", layout_method="noise_adaptive", approximation_degree=1) 

qc = qc.decompose(reps=10)

job = simulator.run(compiled_circuit, shots=10000) 
result = job.result().get_counts() 
print(result)