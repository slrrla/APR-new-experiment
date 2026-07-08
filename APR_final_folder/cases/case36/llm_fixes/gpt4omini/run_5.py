from qiskit import QuantumRegister, QuantumCircuit, Aer, execute

qubit = QuantumRegister(1, 'qubit')
circuit = QuantumCircuit(qubit)

circuit.x(qubit[0])  # Apply X gate to the first qubit
# Removed the incorrect wait operation
circuit.rx(3.1416, qubit[0])  # Apply RX gate to the first qubit

backend = Aer.get_backend('statevector_simulator')
job = execute(circuit, backend)
result = job.result()
outputstate = result.get_statevector(circuit, decimals=3)
print(outputstate)