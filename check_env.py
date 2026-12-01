#!/usr/bin/env python3
"""
flutter-env-check: Zero-dependency CLI tool to verify Flutter, Android, Java & Web dev readiness.
"""
import shutil
import subprocess
import sys


CHECKS = [
    ("Git", ["git", "--version"]),
    ("Flutter SDK", ["flutter", "--version"]),
    ("Dart SDK", ["dart", "--version"]),
    ("Android ADB", ["adb", "--version"]),
    ("Java (JDK)", ["java", "-version"]),
    ("Node.js", ["node", "--version"]),
    ("Python 3", ["python", "--version"]),
]


def run_check(name: str, cmd: list[str]) -> bool:
    exe = shutil.which(cmd[0])
    if not exe:
        print(f"  [MISSING] {name:<14} -> '{cmd[0]}' not found in PATH")
        return False
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=8)
        out = (proc.stdout or proc.stderr or "").strip().splitlines()
        first_line = out[0] if out else "Installed"
        print(f"  [OK]      {name:<14} -> {first_line[:70]}")
        return True
    except Exception as exc:
        print(f"  [WARN]    {name:<14} -> Found at {exe} ({exc})")
        return False


def main() -> int:
    print("\n=== Mobile & Web Dev Environment Check ===\n")
    passed = sum(1 for name, cmd in CHECKS if run_check(name, cmd))
    print(f"\nSummary: {passed}/{len(CHECKS)} tools ready.\n")
    return 0 if passed >= 3 else 1


if __name__ == "__main__":
    sys.exit(main())
