from qiskit.circuit.library import EfficientSU2
circuit = EfficientSU2(1)
# set global_phase to the numeric value directly (do not use a Parameter here)
circuit.global_phase = 0.001
print(circuit.parameters)
print(circuit.global_phase)
