
from qiskit.providers.fake_provider import FakeBelem
from qiskit.transpiler.preset_passmanagers import (
    generate_preset_pass_manager,
    PassManagerConfig,
)

backend = FakeBelem()
pm_config = PassManagerConfig(backend=backend, routing_method='sabre')  # use a supported routing strategy
pass_manager = generate_preset_pass_manager(
    optimization_level=3,
    pass_manager_config=pm_config
)
