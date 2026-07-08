preparation_basis=PauliMeasurementBasis()


from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit_ibm_runtime.fake_provider import FakeParisV2 as FakeParis

from qiskit_experiments.library import ProcessTomography
from qiskit_experiments.library.tomography.basis.pauli_basis import (
    PauliMeasurementBasis,
    PauliPreparationBasis,
)

# Simulator based on a fake backend
backend = AerSimulator.from_backend(FakeParis())

# Circuit to characterize
circ = QuantumCircuit(1, 1)
circ.x(0)

# Process tomography experiment
tomo = ProcessTomography(
    circuit=circ,
    measurement_basis=PauliMeasurementBasis(),
    preparation_basis=PauliPreparationBasis(),
    measurement_indices=None,
    preparation_indices=None,
    basis_indices=None,
    physical_qubits=None,
)

print(f"There are {len(tomo.circuits())} circuits to run")

# Run with analysis
experiment = tomo.run(backend=backend, analysis=True).block_for_results()

# Optional: inspect analysis results
print(experiment.analysis_results())