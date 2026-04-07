from qiskit.quantum_info import Statevector

# BUG: Creating statevector from raw values without circuit context
ket = Statevector([1.+0.j, 0.+0.j, 0.+0.j, 0.+0.j])
# This works but doesn't tie to any circuit
# User expected ket.draw() to show |00> but it just shows raw values
print(ket)
