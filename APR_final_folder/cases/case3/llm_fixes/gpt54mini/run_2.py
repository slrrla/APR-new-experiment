from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.providers.fake_provider import FakeParis
from qiskit_experiments.library import ProcessTomography
from qiskit_experiments.library.tomography.basis.pauli_basis import (
    PauliMeasurementBasis,
    PauliPreparationBasis
)

backend = AerSimulator.from_backend(FakeParis())

circ = QuantumCircuit(1, 1)
circ.x(0)

tomo = ProcessTomography(
    circuit=circ,
    measurement_basis=PauliMeasurementBasis(),
    preparation_basis=PauliPreparationBasis(),
)

print(f"There are {len(tomo.circuits())} circuits to run")

# Run without analysis
experiment = tomo.run(analysis=False, backend=backend).block_for_results()

# Run with analysis
experiment = tomo.run(analysis=True, backend=backend).block_for_results()
