"""
The original circuit contains an Initialize instruction.  In Qiskit 2.0.x,
CommutativeInverseCancellation incorrectly attempts to construct its inverse,
even though Initialize is non-unitary because it includes a reset operation.

This version decomposes only Initialize into reset + StatePreparation before
running the optimization pass.  The circuit semantics are preserved, while the
buggy inverse path is avoided.
"""

from qiskit import ClassicalRegister, QuantumCircuit, QuantumRegister, transpile
from qiskit.circuit.library import Initialize
from qiskit.transpiler import PassManager
from qiskit.transpiler.passes import CommutativeInverseCancellation
from qiskit_aer import AerSimulator


# The amplitudes are normalized and define the target one-qubit state.
AMPLITUDES = [
    0.6675295366963846 + 0.7159907893058729j,
    0.024362866765987624 - 0.20289888612312826j,
]

qreg = QuantumRegister(5, "q")
creg = ClassicalRegister(5, "c")
circuit = QuantumCircuit(qreg, creg)

circuit.x(qreg[1])
circuit.append(Initialize(AMPLITUDES), [qreg[1]])
circuit.measure(qreg, creg)

simulator = AerSimulator()

# FIX: Qiskit 2.0.x cannot safely apply CommutativeInverseCancellation directly
# to Initialize.  Initialize is defined as reset + StatePreparation, so
# decomposing only this instruction preserves its behavior and prevents the
# pass from trying to create an invalid `initialize_dg` operation.
circuit = circuit.decompose(gates_to_decompose=["initialize"])

p = PassManager(CommutativeInverseCancellation()) 
qc = p.run(circuit) 

compiled_circuit = transpile(
    qc,
    backend=simulator,
    optimization_level=3,
    routing_method="default",
    layout_method="noise_adaptive",
    approximation_degree=1,
    seed_transpiler=42,
)

# Run the circuit that was actually transpiled.  The original code decomposed

job = simulator.run(compiled_circuit, shots=10_000, seed_simulator=42)
counts = job.result().get_counts()
print(counts)