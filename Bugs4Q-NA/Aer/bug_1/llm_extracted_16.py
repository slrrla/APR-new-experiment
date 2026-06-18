from qiskit import *

qr = QuantumRegister(5, 'qr')
cr = ClassicalRegister(5, 'cr')
ghz = QuantumCircuit(qr, cr)

ghz.h(qr[0])
ghz.cx(qr[0], qr[1])
ghz.cx(qr[1], qr[2])
ghz.cx(qr[2], qr[3])
ghz.cx(qr[3], qr[4])
ghz.barrier(qr)
ghz.measure(qr, cr)

# Draw the circuit to visualize
print(ghz.draw())  # Use print to explicitly show the circuit

# Use a simulator suited for circuits with measurements
sim_backend = Aer.get_backend('qasm_simulator')
sim_result = execute(ghz, sim_backend, shots=1024).result()
counts = sim_result.get_counts(ghz)
print(counts)  # This will provide a measurement result