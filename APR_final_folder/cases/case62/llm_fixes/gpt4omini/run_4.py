from qiskit.providers.fake_provider import FakeBelem
from qiskit.transpiler import transpile

backend = FakeBelem()
pass_manager = generate_preset_pass_manager(optimization_level=3, backend=backend)

# Assuming there is a quantum circuit named 'circuit' to transpile
transpiled_circuit = transpile(circuit, pass_manager=pass_manager)