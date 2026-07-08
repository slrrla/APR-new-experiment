from qiskit import *
from qiskit_aer import AerSimulator
from qiskit.circuit.library import XGate

qr = QuantumRegister(36, "qr")
cr = ClassicalRegister(36, 'cr')
qc = QuantumCircuit(qr, cr)

# Apply Hadamard gates to qubits 8 to 11
for i in range(8, 12):
    qc.h(i)

# Create a controlled X gate with 4 control qubits (8-11)
gate = XGate().control(num_ctrl_qubits=4, ctrl_state='1111')

# The control qubits are 8, 9, 10, 11 and the target is 4
qc.append(gate, [8, 9, 10, 11, 4])
qc.barrier()

# Measure all qubits
for i in range(36):
    qc.measure(i, i)

# Draw the circuit and save to a file
qc.draw(output='mpl', filename='out')

# Get the Aer simulator backend
backend_sim = Aer.get_backend('qasm_simulator')

# Transpile the circuit and run the simulation
transpiled_circuit = transpile(qc, backend_sim)
job_sim = backend_sim.run(transpiled_circuit, shots=1024)

# Get the results
result_sim = job_sim.result()
counts = result_sim.get_counts(qc)

# Prepare the result for printing
res = []
for i in counts.keys():
    res.append(i)

print(res)