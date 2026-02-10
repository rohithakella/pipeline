#!/usr/bin/env python
"""Cross-platform build script for the pipeline project."""

import argparse
import os
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
PYTHON_SRC = os.path.join(ROOT, "src", "main", "python")


def _run(cmd, **kwargs):
    print(f">>> {' '.join(cmd)}")
    return subprocess.run(cmd, check=True, **kwargs)


def cmd_install(args):
    """Install project dependencies (use --dev for test deps too)."""
    _run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
    if args.dev:
        _run([sys.executable, "-m", "pip", "install", "pytest"])
    print("\nDependencies installed.")


def cmd_run(args):
    """Run a Spark job.  Usage: build.py run --job sample_job --env dev"""
    _run(
        [sys.executable, "-m", "app.entrypoint", "--job", args.job, "--env", args.env],
        cwd=PYTHON_SRC,
    )


def cmd_test(args):
    """Run the test suite with pytest."""
    env = {**os.environ, "PYTHONPATH": PYTHON_SRC}
    cmd = [sys.executable, "-m", "pytest", "tests/", "-v"]
    if args.k:
        cmd += ["-k", args.k]
    _run(cmd, env=env, cwd=ROOT)


def cmd_clean(args):
    """Remove __pycache__ dirs and .pyc files."""
    removed = 0
    for dirpath, dirnames, filenames in os.walk(ROOT):
        if "__pycache__" in dirnames:
            target = os.path.join(dirpath, "__pycache__")
            shutil.rmtree(target)
            removed += 1
        for f in filenames:
            if f.endswith(".pyc"):
                os.remove(os.path.join(dirpath, f))
                removed += 1
    print(f"Cleaned {removed} item(s).")


def main():
    parser = argparse.ArgumentParser(description="Pipeline build tool")
    sub = parser.add_subparsers(dest="command", required=True)

    # install
    p_install = sub.add_parser("install", help="Install dependencies")
    p_install.add_argument("--dev", action="store_true", help="Include dev/test deps")

    # run
    p_run = sub.add_parser("run", help="Run a Spark job")
    p_run.add_argument("--job", required=True, help="Job module name (e.g. sample_job)")
    p_run.add_argument("--env", default="dev", choices=["dev", "staging", "prod"])

    # test
    p_test = sub.add_parser("test", help="Run tests")
    p_test.add_argument("-k", default=None, help="pytest -k filter expression")

    # clean
    sub.add_parser("clean", help="Remove __pycache__ and .pyc files")

    args = parser.parse_args()
    {"install": cmd_install, "run": cmd_run, "test": cmd_test, "clean": cmd_clean}[
        args.command
    ](args)


if __name__ == "__main__":
    main()
