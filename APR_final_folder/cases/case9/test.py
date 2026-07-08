# intent: pulse.build should record a ShiftPhase instruction parametrized by 'phase' on the drive channel
# bug_type: WRONG_OUTPUT
import os, runpy, unittest
from qiskit import pulse
from qiskit.pulse import Schedule
from qiskit.pulse.instructions import ShiftPhase
from qiskit.circuit import Parameter

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_9.py"))

def _schedule(path):
    ns = runpy.run_path(path)
    scheds = [v for v in ns.values()
              if isinstance(v, (Schedule, pulse.ScheduleBlock))]
    assert scheds, "no pulse schedule produced by the script"
    return scheds[-1]

class Test(unittest.TestCase):
    def test_intent(self):
        sched = _schedule(MUT)
        insts = list(sched.instructions)
        # INTENT: exactly one ShiftPhase instruction should be recorded
        self.assertEqual(len(insts), 1,
                         "expected exactly one recorded instruction (ShiftPhase)")

        # instructions() returns tuples of (time, instruction)
        inst = insts[0]
        if isinstance(inst, tuple):
            inst = inst[-1]
        self.assertIsInstance(inst, ShiftPhase)

        # the phase must be the unbound Parameter 'phase'
        phase_val = inst.phase
        self.assertTrue(isinstance(phase_val, Parameter) or
                        hasattr(phase_val, "parameters"),
                        "phase should be parametrized")
        param_names = {p.name for p in getattr(phase_val, "parameters",
                                               {phase_val})}
        self.assertIn("phase", param_names)

        # channel should be drive channel index 0
        self.assertEqual(inst.channel.index, 0)
        self.assertEqual(inst.channel.name, pulse.DriveChannel(0).name)

if __name__ == '__main__':
    unittest.main(argv=[''])
