from qiskit import QuantumCircuit
from qiskit_experiments.library import ProcessTomography
from qiskit_experiments.library.tomography.basis.pauli_basis import (
    PauliMeasurementBasis,
    PauliPreparationBasis,
)
from qiskit_aer import AerSimulator
from qiskit_ibm_runtime.fake_provider import FakeParis

backend = AerSimulator.from_backend(FakeParis())

circ = QuantumCircuit(1, 1)
circ.x(0)

tomo = ProcessTomography(
    circuit=circ,
    measurement_basis=PauliMeasurementBasis(),
    preparation_basis=PauliPreparationBasis(),
)

print(f"There are {len(tomo.circuits())} circuits to run")

experiment = tomo.run(analysis=True, backend=backend).block_for_results()
print(experiment)
