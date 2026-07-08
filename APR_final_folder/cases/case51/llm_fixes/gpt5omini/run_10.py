
from qiskit.utils import QuantumInstance
from qiskit.providers.aer import QasmSimulator

backend = QasmSimulator()
qi = QuantumInstance(backend=backend, shots=5000, seed_simulator=42, seed_transpiler=42)

# ... build state_prep, oracle, grover_op, problem as before ...

estimator = AmplitudeEstimation(7, quantum_instance=qi)  # also can use the QuantumInstance here
result = estimator.estimate(problem)
print("AE estimate:", result.estimation)

# Correct usage for ML-AE
ml_estimator = MaximumLikelihoodAmplitudeEstimation(7, quantum_instance=qi)
ml_result = ml_estimator.estimate(problem)
print("ML-AE estimate:", ml_result.estimation)
