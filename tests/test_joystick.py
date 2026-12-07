import pytest
import mobile.joystick as mod

CASES = [
    ("jst_safearea_layout", (1,)),
    ("jst_boundary_recenter", (1,)),
    ("jst_multi_touch", (1,)),
    ("jst_orientation_coord", (1,)),
    ("jst_interrupt_reset", (1,)),
    ("jst_sensitivity", (1,)),
    ("load_joystick", (1,)),
    ("build_joystick", (1,)),
    ("render_joystick", (1,)),
    ("validate_joystick", (1,)),
    ("metrics_joystick", (1,)),
    ("audit_joystick", (1,)),
    ("fallback_joystick", (1,)),
    ("determinism_joystick", (1,)),
    ("replay_joystick", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
