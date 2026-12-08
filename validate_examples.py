"""Reference fixture checks; requires jsonschema. Not a production API."""
import json
from pathlib import Path
from collections import deque
from jsonschema import Draft202012Validator

BASE = Path(__file__).resolve().parent / 'shared'
def load(path):
    return json.loads(path.read_text())
schema = load(BASE / 'scenario_schema.json')
Draft202012Validator.check_schema(schema)
validator = Draft202012Validator(schema)

def equilibrium(w, c, b):
    return max(18, min(55, (240 + 3*w - 2*(100-b if c else 0))/10))

def solvable(s):
    i, g = s['initialState'], s['completionConditions']
    required = frozenset(s['objectives'])
    if any(not s[k].strip() for k in ('scenarioId','scenarioName','description')): return False
    if 'verify_temperature' not in required: return False
    if 'replace_filter' in required and not i['filterBlockage']: return False
    if 'reduce_workload' in required and not i['serverWorkload']: return False
    start = (i['serverWorkload'], i['coolingEnabled'], i['filterBlockage'], frozenset())
    queue, seen = deque([start]), {start}
    while queue:
        w,c,b,done = queue.popleft()
        t = equilibrium(w,c,b)
        if done == required and t <= g['maxTemperature'] and c == g['coolingEnabled'] and b <= g['maxFilterBlockage'] and w <= g['maxServerWorkload']:
            return True
        for a in required:
            outcomes = []
            if a in ('inspect_dashboard','inspect_filter') and a not in done: outcomes = [(w,c,b)]
            elif a == 'replace_filter' and b: outcomes = [(w,c,0)]
            elif a == 'enable_cooling' and not c: outcomes = [(w,True,b)]
            elif a == 'disable_cooling' and c: outcomes = [(w,False,b)]
            elif a == 'reduce_workload' and w: outcomes = [(v,c,b) for v in range(w)]
            elif a == 'verify_temperature' and t <= g['maxTemperature'] and a not in done: outcomes = [(w,c,b)]
            for v,d,e in outcomes:
                state = (v,d,e,done | {a})
                if state not in seen:
                    seen.add(state); queue.append(state)
    return False

if __name__ == '__main__':
    for p in sorted((BASE / 'example_scenarios').glob('*.json')):
        s = load(p)
        validator.validate(s)
        assert solvable(s), f'Unsolvable: {p.name}'
        print(f'PASS {p.name}: valid schema and reachable objectives')
    # Negative checks
    import copy
    s = load(BASE/'example_scenarios/blocked_filter.json')
    bad = copy.deepcopy(s); bad['initialState']['serverWorkload'] = 150
    assert not validator.is_valid(bad)
    bad = copy.deepcopy(s); bad['objectives'].append('repair_water_pipe')
    assert not validator.is_valid(bad)
    bad = copy.deepcopy(s); bad['completionConditions']['maxTemperature'] = 18
    assert validator.is_valid(bad) and not solvable(bad)
    bad = copy.deepcopy(s); bad['objectives'].remove('replace_filter')
    assert not solvable(bad)
    print('PASS four negative checks')
