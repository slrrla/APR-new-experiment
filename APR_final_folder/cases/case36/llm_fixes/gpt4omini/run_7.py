from qiskit import QuantumRegister, QuantumCircuit, execute, Aer

qubit = QuantumRegister(1, 'qubit')
circuit = QuantumCircuit(qubit)

circuit.x(qubit)  # Apply X gate
circuit.rx(3.1416, qubit)  # Apply RX rotation

backend = Aer.get_backend('statevector_simulator')
job = execute(circuit, backend)
result = job.result()
outputstate = result.get_statevector(circuit, decimals=3)
print(outputstate)