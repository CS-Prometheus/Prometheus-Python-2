#!/usr/bin/env python3
"""
Friendly test runner for the Python 2 (OOP) exercises.

Usage:
    python run_tests.py                                          # run every exercise
    python run_tests.py lesson_01                                # run just one lesson
    python run_tests.py exercise_01_classes_and_objects_classwork # run just one exercise
"""

import re
import subprocess
import sys
from pathlib import Path

EXERCISES_DIR = Path(__file__).parent / "exercises"

# Matches pytest's short summary line, e.g.:
#   "3 passed in 0.02s"
#   "2 passed, 1 failed in 0.03s"
#   "1 failed, 2 errors in 0.01s"
# pytest doesn't guarantee an order (failures are often printed FIRST), so
# each category is matched independently rather than as one fixed sequence.
PASSED_RE = re.compile(r"(\d+) passed")
FAILED_RE = re.compile(r"(\d+) failed")
ERRORS_RE = re.compile(r"(\d+) error")


def pretty_name(folder_name: str) -> str:
    """exercise_01_classes_and_objects_classwork -> Exercise 01 - Classes And Objects Classwork"""
    parts = folder_name.split("_")
    if parts and parts[0] == "exercise":
        parts = parts[1:]
    if parts and parts[0].isdigit():
        number, words = parts[0], parts[1:]
        title = " ".join(w.capitalize() for w in words)
        return f"Exercise {number} - {title}"
    return folder_name.replace("_", " ").title()


def pretty_lesson_name(folder_name: str) -> str:
    """lesson_01 -> Lesson 01"""
    parts = folder_name.split("_")
    if len(parts) == 2 and parts[0] == "lesson":
        return f"Lesson {parts[1]}"
    return folder_name.replace("_", " ").title()


def run_one(exercise_dir: Path):
    result = subprocess.run(
        [sys.executable, "-m", "pytest", str(exercise_dir), "-q", "--tb=short"],
        capture_output=True,
        text=True,
    )
    output = result.stdout + result.stderr

    # The final summary line (e.g. "6 failed, 2 passed in 0.02s" or
    # "8 passed in 0.01s") is the last line that ends with "in <seconds>s".
    passed = failed = errors = 0
    for line in output.splitlines():
        if not re.search(r"in [\d.]+s\s*$", line):
            continue
        p = PASSED_RE.search(line)
        f = FAILED_RE.search(line)
        e = ERRORS_RE.search(line)
        if p or f or e:
            passed = int(p.group(1)) if p else 0
            failed = int(f.group(1)) if f else 0
            errors = int(e.group(1)) if e else 0

    total = passed + failed + errors
    ok = result.returncode == 0
    return ok, passed, total, output


def find_exercise_dirs():
    """Recursively find every exercise folder (any depth) that has a test_exercise.py."""
    return sorted(
        p.parent for p in EXERCISES_DIR.rglob("test_exercise.py")
    )


def main():
    if not EXERCISES_DIR.exists():
        print(f"Couldn't find an 'exercises' folder at {EXERCISES_DIR}")
        sys.exit(1)

    requested = sys.argv[1] if len(sys.argv) > 1 else None

    exercise_dirs = find_exercise_dirs()

    if requested:
        exercise_dirs = [
            d for d in exercise_dirs
            if d.name == requested or d.parent.name == requested
        ]
        if not exercise_dirs:
            print(f"No lesson or exercise folder named '{requested}' found.")
            sys.exit(1)

    if not exercise_dirs:
        print("No exercises with tests found yet.")
        sys.exit(0)

    print()
    any_failed = False
    failing_output = {}
    current_lesson = None

    for ex_dir in exercise_dirs:
        lesson_folder = ex_dir.parent.name
        if lesson_folder != current_lesson:
            current_lesson = lesson_folder
            print(pretty_lesson_name(lesson_folder))

        label = pretty_name(ex_dir.name)
        ok, passed, total, output = run_one(ex_dir)
        dots = "." * max(3, 48 - len(label))
        status = "PASS" if ok else "FAIL"
        print(f"  {label} {dots} {status} ({passed}/{total})")
        if not ok:
            any_failed = True
            failing_output[f"{pretty_lesson_name(lesson_folder)} / {label}"] = output

    print()

    if failing_output:
        print("-" * 60)
        print("Details for failing exercises:")
        print("-" * 60)
        for label, output in failing_output.items():
            print(f"\n>>> {label}\n")
            print(output)

    sys.exit(1 if any_failed else 0)


if __name__ == "__main__":
    main()
