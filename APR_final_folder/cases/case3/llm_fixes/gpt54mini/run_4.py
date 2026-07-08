from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator
from qiskit.test.mock import FakeParis
from qiskit_experiments.library import ProcessTomography
from qiskit_experiments.library.tomography.basis.pauli_basis import (
    PauliPreparationBasis,
    PauliMeasurementBasis,
)

backend = AerSimulator.from_backend(FakeParis())

# No classical register needed for process tomography
circ = QuantumCircuit(1)
circ.x(0)

tomo = ProcessTomography(
    circuit=circ,
    measurement_basis=PauliMeasurementBasis(),
    preparation_basis=PauliPreparationBasis(),
)

print(f"There are {len(tomo.circuits())} circuits to run")

# Run with analysis enabled
experiment = tomo.run(backend=backend).block_for_results()
