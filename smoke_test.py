import subprocess, sys
result = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests"], check=False)
raise SystemExit(result.returncode)
