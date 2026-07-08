from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit_ibm_runtime.fake_provider import FakeParis
from qiskit_experiments.library import ProcessTomography
from qiskit_experiments.library.tomography.basis.pauli_basis import (
    PauliMeasurementBasis,
    PauliPreparationBasis,
)

backend = AerSimulator.from_backend(FakeParis())

# Quantum-only circuit for process tomography
circ = QuantumCircuit(1)
circ.x(0)

tomo = ProcessTomography(
    circuit=circ,
    measurement_basis=PauliMeasurementBasis(),
    preparation_basis=PauliPreparationBasis(),
)

print(f"There are {len(tomo.circuits())} circuits to run")

# Run with analysis enabled
experiment_data = tomo.run(backend=backend).block_for_results()
print(experiment_data.analysis_results())
