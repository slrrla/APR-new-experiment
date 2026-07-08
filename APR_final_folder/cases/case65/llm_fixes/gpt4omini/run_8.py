from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer 
from qiskit.circuit.library import Initialize, XGate 
from qiskit.transpiler.passes import CommutativeInverseCancellation 
from qiskit.transpiler import PassManager

qreg = QuantumRegister(5) 
creg = ClassicalRegister(5) 
qc = QuantumCircuit(qreg, creg) 

# Correcting the Initialize vector to have size 2^n for a single qubit
init_vector = [(0.6675295366963846 + 0.7159907893058729j), (0.024362866765987624 - 0.20289888612312826j)]
qc.append(Initialize(init_vector), [qreg[1]])

# Apply the XGate after initialization
qc.append(XGate(), [qreg[1]])

qc.measure(qreg[0], creg[0]) 
qc.measure(qreg[1], creg[1]) 
qc.measure(qreg[2], creg[2]) 
qc.measure(qreg[3], creg[3]) 
qc.measure(qreg[4], creg[4]) 

simulator = Aer.get_backend("aer_simulator") 

p = PassManager(CommutativeInverseCancellation()) 
qc = p.run(qc) 

compiled_circuit = transpile(qc, backend=simulator, optimization_level=3, routing_method="default", layout_method="noise_adaptive", approximation_degree=1)

# Call decompose after transpilation
compiled_circuit = compiled_circuit.decompose(reps=10)

job = simulator.run(compiled_circuit, shots=10000) 
result = job.result().get_counts() 
print(result)