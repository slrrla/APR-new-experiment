state = QuantumCircuit(2)

state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)


from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector, SparsePauliOp
from qiskit_aer import AerSimulator
import numpy as np

# Prepare qubit 0 in |-i> = (|0> - i|1>) / sqrt(2)
# This gives <Z> = 0 and <Y> = -1, so <Z - iY> = i
qc = QuantumCircuit(2)
qc.h(0)
qc.sdg(0)

print(qc)

# Observable: (Z ^ I) - 1j * (Y ^ I)
# In qiskit.quantum_info form:
obs = SparsePauliOp(["ZI", "YI"], coeffs=[1.0, -1j])

# Exact statevector expectation value
sv = Statevector.from_instruction(qc)
exp_val = sv.expectation_value(obs)

print("Statevector expectation:", exp_val)

# Shot-based estimate using AerSimulator
sim = AerSimulator()
shots = 100000

# Measure ZI expectation
qc_z = qc.copy()
qc_z.save_expectation_value(SparsePauliOp("ZI"), [0, 1], label="exp_z")

# Measure YI expectation
qc_y = qc.copy()
qc_y.save_expectation_value(SparsePauliOp("YI"), [0, 1], label="exp_y")

result_z = sim.run(qc_z, shots=shots).result()
result_y = sim.run(qc_y, shots=shots).result()

exp_z = result_z.data(0)["exp_z"]
exp_y = result_y.data(0)["exp_y"]

sampled_exp_val = exp_z - 1j * exp_y

print("Sampled expectation:", sampled_exp_val)