from qiskit.providers.fake_provider import FakeBelem
from qiskit.transpiler.preset_passmanagers import generate_preset_pass_manager

# Initialize the backend
backend = FakeBelem()

# Generate the pass manager with the optimization level only
pass_manager = generate_preset_pass_manager(optimization_level=3, backend=backend)

# Note: Routing method is not required and has been removed.