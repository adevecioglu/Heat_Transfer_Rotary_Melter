"""Run current numerical and integration checks, keeping all logs in outputs."""
import argparse
from datetime import datetime
import json
import os
import subprocess
import sys
from time import perf_counter
from rotary_melter.Paths import PROJECT_ROOT, OUTPUTS_DIR, node_executable


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--desktop', action='store_true', help='Also run the hidden WebView2 integration test')
    parser.add_argument('--skip-native', action='store_true', help='Skip native contact regression checks')
    args = parser.parse_args()
    output = OUTPUTS_DIR / 'checks' / datetime.now().strftime('%Y%m%d_%H%M%S_%f')
    output.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, PYTHONUTF8='1', PYTHONIOENCODING='utf-8',
               TEMP=str(output), TMP=str(output), PYTHONPATH=str(PROJECT_ROOT))
    tasks = [('python_workflow', [sys.executable, '-m', 'unittest', 'discover', '-s', str(PROJECT_ROOT/'tests'), '-v'])]
    javascript_tests = sorted((PROJECT_ROOT/'tests'/'javascript').glob('test_*.js'))
    node = None
    node_error = None
    if javascript_tests:
        try:
            node = node_executable()
        except (OSError, RuntimeError) as error:
            node_error = str(error)
    tasks += [(test.stem, [node, str(test)] if node is not None else None)
              for test in javascript_tests]
    if not args.skip_native:
        tasks += [('native_contacts', [sys.executable, '-m', 'tests.native_motion_checks'])]
    if args.desktop:
        tasks += [('desktop', [sys.executable, str(PROJECT_ROOT/'app.py'), '--self-test', str(output/'desktop.json')])]
    results = []
    for name, command in tasks:
        returncode = None
        timed_out = False
        started = perf_counter()
        try:
            if command is None:
                raise FileNotFoundError(f'Could not resolve Node.js: {node_error}')
            result = subprocess.run(command, cwd=output, env=env, capture_output=True, text=True,
                                    encoding='utf-8', errors='replace', timeout=420)
            text = result.stdout+'\n'+result.stderr
            returncode = result.returncode
        except subprocess.TimeoutExpired as error:
            timed_out = True
            text = f'Timed out after {error.timeout} seconds.'
            # Depending on the platform, text-mode timeouts can carry bytes.
            # The child can be stopped in the middle of a UTF-8 character.
            for channel, captured in (('stdout', error.stdout), ('stderr', error.stderr)):
                if isinstance(captured, bytes):
                    captured = captured.decode('utf-8', errors='replace')
                if captured:
                    text += f'\n\nPartial {channel}:\n{captured}'
        except OSError as error:
            text = f'Could not start check: {error}'
        seconds = perf_counter() - started
        passed = returncode == 0
        (output / (name+'.log')).write_text(text, encoding='utf-8')
        results.append({'name': name, 'passed': passed, 'returncode': returncode,
                        'timed_out': timed_out, 'seconds': seconds, 'log': name+'.log'})
        print(f"{name}: {'PASS' if passed else 'FAIL'} ({seconds:.2f} s)", flush=True)
        if not passed:
            print(text[-1800:], flush=True)
    report = {'passed': all(item['passed'] for item in results), 'checks': results}
    (output/'results.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
    print('Reports:', output, flush=True)
    return 0 if report['passed'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
