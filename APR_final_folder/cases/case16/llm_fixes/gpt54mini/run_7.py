from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

# Build GHZ state-preparation circuit (no measurements)
ghz = QuantumCircuit(5)
ghz.h(0)
ghz.cx(0, 1)
ghz.cx(1, 2)
ghz.cx(2, 3)
ghz.cx(3, 4)

# Save the statevector before any measurement
ghz.save_statevector()

# Simulate
sim_backend = AerSimulator(method='statevector')
sim_result = sim_backend.run(ghz).result()

# Extract and print the statevector
statevec = sim_result.get_statevector()
print(statevec)

# If you want a measured version, make a separate circuit:
meas = ghz.remove_final_measurements(inplace=False)
meas.measure_all()
print(meas.draw())