[a8[0], a8[1], a8[0], a8[1]]
  

from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, AncillaRegister

# Build the Bell circuit
bell = QuantumCircuit(2, name="bell")
bell.h(0)
bell.cx(0, 1)

# Build the circuit with ancillas
q = QuantumRegister(2, "q")
c_reg = ClassicalRegister(2, "c")
a = AncillaRegister(2, "a")
c = QuantumCircuit(q, c_reg, a)

print("Before composition:")
print(c.ancillas)

# Safe fix: create a new circuit and compose explicitly instead of using tensor(..., inplace=True)
# Total qubits = bell(2) + c(4) = 6
out = QuantumCircuit(*bell.qregs, *c.qregs, *c.cregs)

# Place bell on the first two qubits
out.compose(bell, qubits=out.qubits[:bell.num_qubits], inplace=True)

# Place c on the remaining qubits
out.compose(c, qubits=out.qubits[bell.num_qubits:bell.num_qubits + c.num_qubits], inplace=True)

print("After safe composition:")
print(out.ancillas)

# Optional sanity check
assert len(out.ancillas) == 2, "Ancilla list should contain exactly the original ancilla qubits."