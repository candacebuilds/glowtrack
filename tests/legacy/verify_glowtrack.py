"""Baseline characterization checks. Run: python verify_glowtrack.py PATH_TO_SOURCE
Uses temporary working directories and fictional inputs only. Does not modify source.
A reproduced limitation is not a successful product acceptance test.
"""
import json
from pathlib import Path
import subprocess
import sys
import tempfile

source = Path(sys.argv[1]).resolve(strict=True)
results = []

def run(cwd, inputs):
    return subprocess.run([sys.executable, str(source)], cwd=cwd,
                          input=inputs, text=True, encoding='utf-8',
                          capture_output=True, timeout=10,
                          env={**__import__('os').environ, 'PYTHONIOENCODING':'utf-8'})

def check(name, condition, limitation=False):
    status = ('REPRODUCED' if limitation else 'PASS') if condition else 'NOT CONFIRMED'
    results.append((name, status))
    print(f'{status}: {name}')

with tempfile.TemporaryDirectory() as folder:
    p = Path(folder)
    data = p / 'glowtrack_data.json'
    r = run(p, 'x\n7\n')
    check('Invalid menu option and clean exit', r.returncode == 0 and 'Invalid option' in r.stdout and 'Thank you for using GlowTrack' in r.stdout and r.stdout.count('Welcome to GlowTrack') == 2)
    r = run(p, '1\nhappy\n1\nsad\n1\nstressed\n1\ntired\n7\n')
    check('Four recognized mood responses', r.returncode == 0 and all(x in r.stdout for x in ['I love that for you','Tomorrow is a new day','You’re doing your best','Rest is productive too']))
    r = run(p, '3\n7\n')
    check('Affirmation drawn from predefined list', r.returncode == 0 and any(x in r.stdout for x in ['You are growing every day','Small progress still counts','You are allowed to rest','You are stronger than you think','One step at a time is still movement']))
    r = run(p, '2\nyes\nno\nyes\nno\n7\n')
    check('Habit counter reports 2/4', r.returncode == 0 and 'Habits Completed: 2 /4' in r.stdout)
    r = run(p, '4\n24\n4\n40\n4\n64\n4\n80\n7\n')
    check('Hydration totals and remaining values at 24, 40, 64, 80 oz', r.returncode == 0 and all(f'Current Total: {n} oz' in r.stdout for n in (24,40,64,80)) and 'Remaining: 40 oz' in r.stdout and 'Remaining: 24 oz' in r.stdout and r.stdout.count('Remaining: 0 oz')==2)
    r = run(p, '6\n7\n')
    check('Missing journal file raises FileNotFoundError', r.returncode != 0 and 'FileNotFoundError' in r.stderr, True)
    r = run(p, '5\nFictional test entry A\n7\n')
    check('Journal creates JSON file', r.returncode == 0 and data.exists() and json.loads(data.read_text()) == {'journal':'Fictional test entry A'})
    r = run(p, '6\n7\n')
    check('Journal retrieval in a new process', r.returncode == 0 and 'Fictional test entry A' in r.stdout)
    r = run(p, '5\nFictional test entry B\n7\n')
    check('Second journal replaces first', r.returncode == 0 and json.loads(data.read_text()) == {'journal':'Fictional test entry B'}, True)
    r = run(p, '5\n\n7\n')
    check('Empty journal is saved', r.returncode == 0 and json.loads(data.read_text()) == {'journal':''}, True)
    data.write_text('{invalid')
    r = run(p, '6\n7\n')
    check('Malformed JSON raises JSONDecodeError', r.returncode != 0 and 'JSONDecodeError' in r.stderr, True)
    data.write_text('{}')
    r = run(p, '6\n7\n')
    check('Missing journal key raises KeyError', r.returncode != 0 and 'KeyError' in r.stderr, True)
    r = run(p, '4\nabc\n7\n')
    check('Nonnumeric water input raises ValueError', r.returncode != 0 and 'ValueError' in r.stderr, True)
    r = run(p, '4\n-5\n7\n')
    check('Negative hydration input accepted', r.returncode == 0 and 'Current Total: -5 oz' in r.stdout and 'Remaining: 69 oz' in r.stdout, True)
    r = run(p, '4\n24\n4\n16\n7\n')
    check('Hydration resets between calls', r.returncode == 0 and r.stdout.count('Current Total: 0 oz') == 2 and 'Current Total: 16 oz' in r.stdout and 'Current Total: 40 oz' not in r.stdout, True)
    r = run(p, '1\nHAPPY\n7\n')
    check('Uppercase mood bypasses tailored response', r.returncode == 0 and 'Your mood today is: HAPPY' in r.stdout and 'I love that for you' not in r.stdout, True)
    r = run(p, '2\nmaybe\nno\nno\nno\n7\n')
    check('Unexpected habit response silently treated as incomplete', r.returncode == 0 and 'Habits Completed: 0 /4' in r.stdout and 'try again tomorrow' in r.stdout, True)

print(f'\n{len(results)} scenarios: {sum(s=="PASS" for _,s in results)} functional passes, {sum(s=="REPRODUCED" for _,s in results)} reproduced limitations, {sum(s=="NOT CONFIRMED" for _,s in results)} not confirmed.')
sys.exit(any(s=='NOT CONFIRMED' for _,s in results))
