from qiskit import QuantumCircuit

# Evolution under 0.5 * X corresponds to an Rx rotation by angle 1.0
qc = QuantumCircuit(1)
qc.rx(1.0, 0)

instruction = qc.to_instruction()

print(instruction)


from qiskit.circuit.library import RXGate

instruction = RXGate(1.0)
print(instruction)