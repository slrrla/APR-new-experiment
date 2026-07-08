
from qiskit.providers.fake_provider import FakeBelem
from qiskit.transpiler.preset_passmanagers import generate_preset_pass_manager
from qiskit.transpiler import PassManagerConfig

backend = FakeBelem()

pm_config = PassManagerConfig(
    coupling_map=backend.configuration().coupling_map,
    backend_properties=backend.properties(),
    basis_gates=backend.configuration().basis_gates,
    routing_method="sabre"   # choose a valid routing method: "sabre", "lookahead", "basic", ...
)

pass_manager = generate_preset_pass_manager(
    optimization_level=3,
    pass_manager_config=pm_config
)
