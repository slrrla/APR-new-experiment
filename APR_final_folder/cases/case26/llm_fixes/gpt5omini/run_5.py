
from qiskit import QuantumCircuit, transpile, Aer

circuit = QuantumCircuit(2)
circuit.h(0)
circuit.h(1)
circuit.cx(0, 1)
circuit.measure_all()

backend = Aer.get_backend('aer_simulator')   # modern, supported backend
tcirc = transpile(circuit, backend)
job = backend.run(tcirc, shots=1024)
result = job.result()

counts = result.get_counts()   # safer than passing the circuit object
print(counts)
print(circuit)
