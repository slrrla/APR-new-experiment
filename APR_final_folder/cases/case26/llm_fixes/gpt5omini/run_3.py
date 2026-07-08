
from qiskit import QuantumCircuit, transpile
from qiskit.providers.aer import AerSimulator

# create a 2-qubit circuit with 2 classical bits
circuit = QuantumCircuit(2, 2)
circuit.h(0)
circuit.h(1)
circuit.cx(0, 1)
# measure into the classical bits
circuit.measure([0, 1], [0, 1])

# instantiate the modern simulator
backend = AerSimulator()

# transpile for the simulator and run
tcirc = transpile(circuit, backend)
job_sim = backend.run(tcirc, shots=1024)
result_sim = job_sim.result()

# get counts (no need to pass the circuit object)
counts = result_sim.get_counts()
print(counts)
print(circuit)
