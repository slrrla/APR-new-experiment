# Modern Qiskit solution using primitives + gradients
# Compatible with newer Qiskit versions where opflow is deprecated/removed.

from qiskit.circuit.library import RealAmplitudes
from qiskit.quantum_info import SparsePauliOp

# Try the modern estimator gradient API first
try:
    from qiskit.primitives import StatevectorEstimator
    from qiskit_algorithms.gradients import ParamShiftEstimatorGradient, FiniteDiffEstimatorGradient

    ansatz = RealAmplitudes(num_qubits=1, reps=1)
    observable = SparsePauliOp.from_list([("Z", 1.0)])
    params = list(ansatz.parameters)
    values = [[0.1] * len(params)]

    estimator = StatevectorEstimator()

    gradient_methods = {
        "param_shift": ParamShiftEstimatorGradient(estimator),
        "finite_difference": FiniteDiffEstimatorGradient(estimator),
    }

    for name, grad in gradient_methods.items():
        job = grad.run(
            circuits=[ansatz],
            observables=[observable],
            parameter_values=values,
            parameters=[params],
        )
        result = job.result()
        print(f"{name} is ok: {result.gradients}")

except ImportError:
    # Fallback for older Qiskit versions that still support opflow
    from qiskit.opflow import CircuitStateFn, PauliSumOp, StateFn, ExpectationFactory
    from qiskit.opflow.gradients import Gradient

    ansatz = RealAmplitudes(num_qubits=1, reps=1)
    observable = PauliSumOp.from_list([("Z", 1.0)])

    # Build an expectation expression instead of differentiating a bare state
    psi = CircuitStateFn(ansatz)
    measurable_expression = StateFn(observable, is_measurement=True) @ psi
    expectation = ExpectationFactory.build(operator=measurable_expression)

    # Use method names that are commonly accepted in older opflow
    methods = ["param_shift", "lin_comb"]

    for method in methods:
        grad = Gradient(method=method).convert(expectation)
        print(f"{method} is ok: {grad}")


  import qiskit
  print(qiskit.__version__)