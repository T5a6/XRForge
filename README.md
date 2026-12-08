# XRForge | Shared developer contract v1.0

Start here. This package is a proposed freeze candidate for the three-person MVP; approve it together and commit the shared folder unchanged to the common repository. It contains contracts and test fixtures, not a deployed backend, configured Huawei service or Unity implementation.

## Files
- shared/scenario_schema.json: formal JSON Schema (Draft 2020-12).
- shared/capabilities.json: equipment IDs, interaction IDs and effects.
- shared/simulation_rules.md: physics, alarms, objective tracking and semantic validation.
- shared/example_scenarios/: four valid configurations, including the exact supplied blocked-filter JSON.
- shared/api_contract.md: HTTP request, response and integration agreement.
- shared/ai_instructions.md: starter instructions for the AI member.
- validate_examples.py: local schema and reachability check for the four fixtures.

## Start independently today
| Member | First action | Deliverable to teammates |
|---|---|---|
| Unity | Load blocked_filter.json locally; map exact fields and capability IDs; implement rules; test all fixtures | Unity JSON loader, controls, scenario evaluation; API client later |
| AI | Configure Nexent/MaaS with verified Huawei references, schema, capability registry, rules and starter instructions; test prompts | Working AI invocation details, authentication setup instructions (no secrets committed), raw JSON examples |
| Backend | Implement FastAPI endpoints and schema/semantic validation; initially return fixtures | Working mock endpoint and validator; later wire in AI |

## Integration sequence
1. Unity loads local fixtures and passes all four exercises.
2. Backend returns the same fixture through POST /scenario/generate; Unity calls that endpoint and loads it.
3. AI member demonstrates generation from a natural-language prompt; backend integrates the real service.
4. Backend validates generated JSON, assigns unique ID if needed and returns it to Unity. Unity executes it locally. Test invalid requests and unreachable conditions too.

## Decisions to approve before freeze
Original contract retained. Additional defaults selected for interoperability: initial temperature starts at equilibrium; 1°C/s example transition; integer workload steps; exact success conditions for actions; verification required; strict unknown-field rejection; backend may normalize generated IDs; API error codes and JSON response shape; backend checks reachability using only declared corrective objectives. No instructor UI specified in source: use a Unity text input or backend API test client initially, then agree on final demo UI. Huawei service endpoint, credentials, model and actual integration method must be supplied by AI member after setup; no service access is assumed. Numeric thermal model and alarm settings are synthetic, not verified manufacturer specifications.

## Local tests
Install Python dependency with `python -m pip install jsonschema`, then run `python validate_examples.py` from this folder. All four fixtures should pass. This is a reference test, not a complete production backend.
