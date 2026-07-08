# After the existing in-place merging of registers / qubits is done,
# rebuild the ancilla list from the current qubit list to avoid duplicates.

from qiskit.circuit.register import AncillaRegister

# Reconstruct ancilla bookkeeping deterministically from the qubit list.
self._ancillas = []
for qubit in self._qubits:           # iterate the canonical qubit ordering
    if isinstance(qubit.register, AncillaRegister):
        self._ancillas.append(qubit)
