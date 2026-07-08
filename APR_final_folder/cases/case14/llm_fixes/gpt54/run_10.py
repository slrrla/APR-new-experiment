state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)


obs = (Z ^ I) - 1j * (Y ^ I)


from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector, SparsePauliOp
from qiskit_aer import AerSimulator

# Prepare |-i> on qubit 0 so that:
# <Z> = 0, <Y> = -1  =>  <Z - iY> = i
qc = QuantumCircuit(2)
qc.h(0)
qc.sdg(0)

print(qc)

# Observable: (Z ^ I) - 1j * (Y ^ I)
# In Pauli-string notation for 2 qubits:
# "ZI" means Z on qubit 1? No: for qiskit.quantum_info Pauli labels are ordered
# left-to-right as q_{n-1}...q_0, so to act on qubit 0 use "IZ" and "IY".
obs = SparsePauliOp(["IZ", "IY"], coeffs=[1.0, -1j])

# Exact expectation value from statevector
sv = Statevector.from_instruction(qc)
exact = sv.expectation_value(obs)
print("Exact:", exact)

# Shot-based estimate using AerSimulator
sim = AerSimulator()
shots = 100000

# Measure Z on qubit 0
qc_z = qc.copy()
qc_z.measure_all()

result_z = sim.run(qc_z, shots=shots).result()
counts_z = result_z.get_counts()

# Expectation of Z on qubit 0 from counts
# Bitstrings are ordered c1c0 for a 2-qubit measure_all circuit.
exp_z = 0.0
for bitstring, count in counts_z.items():
    q0 = int(bitstring[-1])
    exp_z += (1 if q0 == 0 else -1) * count / shots

# Measure Y on qubit 0 by rotating Y-basis to Z-basis: Sdg then H
qc_y = qc.copy()
qc_y.sdg(0)
qc_y.h(0)
qc_y.measure_all()

result_y = sim.run(qc_y, shots=shots).result()
counts_y = result_y.get_counts()

exp_y = 0.0
for bitstring, count in counts_y.items():
    q0 = int(bitstring[-1])
    exp_y += (1 if q0 == 0 else -1) * count / shots

sampled = exp_z - 1j * exp_y

print("Sampled:", sampled)


  from qiskit_aer import AerSimulator
  

  from qiskit_aer import Aer