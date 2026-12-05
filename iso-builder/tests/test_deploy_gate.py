"""The deploy job is opt-in (#109): it must never run without an explicit flag.

This repository holds no CLOUDFLARE_API_TOKEN, and the checked-in wrangler
configs still name the legacy domains (projectbluefin.io root,
relay.tunaos.org). An unconditional deploy failed every push to main, and once
credentials exist it could publish to domains this project does not own. The
job therefore runs only when the repository variable ISO_BUILDER_DEPLOY_ENABLED
is 'true', on a push to main, and never on workflow_dispatch.
"""
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / 'tests'))
from ci_sources import CI_YML  # noqa: E402

WORKFLOW = yaml.safe_load(CI_YML.read_text())
JOB = WORKFLOW['jobs']['deploy']


def test_deploy_gate_is_exactly_main_push_and_opt_in():
    # Whole-expression equality, not `in`: a substring check would also pass a
    # `||` form that runs the job on every push to main with the variable unset.
    assert JOB['if'] == (
        "github.ref == 'refs/heads/main' && github.event_name == 'push' "
        "&& vars.ISO_BUILDER_DEPLOY_ENABLED == 'true'"
    )


def test_deploy_waits_for_e2e_and_wasm():
    assert JOB['needs'] == ['e2e', 'wasm']


def test_deploy_steps_still_verify_production():
    names = [step.get('name', '') for step in JOB['steps']]
    assert any(name.startswith('deploy app') for name in names)
    assert any(name.startswith('verify production') for name in names)