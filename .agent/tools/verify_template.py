#!/usr/bin/env python3
"""Generate a project from this Copier template and run the verification suite.

Purpose
-------
A reusable harness skill that proves the template still produces a working
project. It exercises Copier generation, uv locking/syncing, Ruff, mypy, pytest,
bandit, pip-audit, uv build, and a wheel/console-script smoke test.

Inputs
------
--template PATH     Template repository root (default: current directory)
--dest PATH         Destination for the generated project
                    (default: /tmp/py-template-verify)
--project-name NAME PyPI-style project name
--package-name NAME Import package name
--pre-commit BOOL   Pass pre_commit_hooks to Copier (true/false)
--docker BOOL       Pass docker_integration to Copier (true/false)

Outputs
-------
Prints each command; exits non-zero on the first failure.

Note
----
Set ``UV_INDEX`` if your shell points at a private index, e.g.
``UV_INDEX=https://pypi.org/simple``.
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path


def run(command: list[str], cwd: Path | None = None) -> None:
    print("+ " + " ".join(command), flush=True)
    subprocess.run(command, cwd=cwd, check=True)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--template", type=Path, default=Path.cwd())
    parser.add_argument("--dest", type=Path, default=Path("/tmp/py-template-verify"))
    parser.add_argument("--project-name", default="py-template-verify")
    parser.add_argument("--package-name", default="py_template_verify")
    parser.add_argument("--pre-commit", default="true", choices=["true", "false"])
    parser.add_argument("--docker", default="true", choices=["true", "false"])
    args = parser.parse_args()

    template = args.template.resolve()
    dest = args.dest.resolve()

    if dest.exists():
        shutil.rmtree(dest)

    run(
        [
            "uvx",
            "copier",
            "copy",
            "--trust",
            "--defaults",
            "--data",
            f"project_name={args.project_name}",
            "--data",
            f"package_name={args.package_name}",
            "--data",
            "author_full_name=Template Verification",
            "--data",
            "author_email=verify@example.com",
            "--data",
            f"pre_commit_hooks={args.pre_commit}",
            "--data",
            f"docker_integration={args.docker}",
            str(template),
            str(dest),
        ]
    )

    run(["uv", "sync", "--locked", "--all-groups"], cwd=dest)
    run(["uv", "run", "ruff", "check", "."], cwd=dest)
    run(["uv", "run", "ruff", "format", "--check", "."], cwd=dest)
    run(["uv", "run", "mypy"], cwd=dest)
    run(["uv", "run", "pytest", "--cov"], cwd=dest)
    run(["uv", "run", "bandit", "-r", "src"], cwd=dest)
    run(["uv", "run", "pip-audit"], cwd=dest)
    run(["uv", "build"], cwd=dest)

    wheel_venv = dest.parent / f"{dest.name}-wheel-venv"
    if wheel_venv.exists():
        shutil.rmtree(wheel_venv)
    run(["uv", "venv", str(wheel_venv), "--python", "3.13"])

    wheels = sorted((dest / "dist").glob("*.whl"))
    if not wheels:
        print("No wheel produced", file=sys.stderr)
        return 1

    run(
        [
            "uv",
            "pip",
            "install",
            "--python",
            str(wheel_venv / "bin" / "python"),
            str(wheels[0]),
        ]
    )
    run([str(wheel_venv / "bin" / args.project_name)])
    run(
        [
            str(wheel_venv / "bin" / "python"),
            "-c",
            f"import {args.package_name}; print({args.package_name}.__version__)",
        ]
    )

    print("Template verification passed.", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
