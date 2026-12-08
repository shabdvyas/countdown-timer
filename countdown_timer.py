#!/usr/bin/env python3
"""Countdown Timer - count down to a date/time or for a set duration.

Examples:
    python3 countdown_timer.py --duration 10s
    python3 countdown_timer.py --duration 2m30s
    python3 countdown_timer.py --to "2027-01-01 00:00"
    python3 countdown_timer.py --duration 5m --message "Tea is ready!"
"""

import argparse
import re
import sys
import time
from datetime import datetime, timedelta

DURATION_RE = re.compile(r"^(?:(\d+)h)?(?:(\d+)m)?(?:(\d+)s)?$")


def parse_duration(text):
    """Parse '1h30m', '90s', '2m' etc. into total seconds."""
    match = DURATION_RE.match(text.strip().lower())
    if not match or not any(match.groups()):
        raise ValueError("Use a duration like 10s, 2m30s or 1h15m.")
    hours, minutes, seconds = (int(g) if g else 0 for g in match.groups())
    return hours * 3600 + minutes * 60 + seconds


def parse_target(text):
    """Parse 'YYYY-MM-DD HH:MM' or 'YYYY-MM-DD' into a datetime."""
    for fmt in ("%Y-%m-%d %H:%M", "%Y-%m-%d %H:%M:%S", "%Y-%m-%d"):
        try:
            return datetime.strptime(text.strip(), fmt)
        except ValueError:
            continue
    raise ValueError("Use 'YYYY-MM-DD HH:MM' for --to.")


def format_remaining(seconds):
    """Format seconds as HH:MM:SS (or MM:SS when under an hour)."""
    seconds = max(0, int(seconds))
    hours, rem = divmod(seconds, 3600)
    minutes, secs = divmod(rem, 60)
    if hours:
        return f"{hours:02d}:{minutes:02d}:{secs:02d}"
    return f"{minutes:02d}:{secs:02d}"


def run(total_seconds, message="Time's up!", tick=1.0, sleep=time.sleep):
    """Run the countdown, printing the remaining time on one line."""
    end = time.monotonic() + total_seconds
    try:
        while True:
            remaining = end - time.monotonic()
            if remaining <= 0:
                break
            print(f"\rRemaining: {format_remaining(remaining)}  ", end="", flush=True)
            sleep(min(tick, remaining))
    except KeyboardInterrupt:
        print("\nCountdown stopped.")
        return 1
    print(f"\r{message} 🎉" + " " * 20)
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description="Count down to a time or for a duration.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--duration", help="Duration like 10s, 2m30s or 1h15m")
    group.add_argument("--to", help="Target date/time, 'YYYY-MM-DD HH:MM'")
    parser.add_argument("--message", default="Time's up!", help="Message shown at the end")
    args = parser.parse_args(argv)

    try:
        if args.duration:
            total = parse_duration(args.duration)
        else:
            target = parse_target(args.to)
            total = (target - datetime.now()).total_seconds()
            if total <= 0:
                print("That date/time is already in the past.")
                return 1
    except ValueError as exc:
        print(f"Error: {exc}")
        return 1

    print(f"Counting down {format_remaining(total)}...")
    return run(total, args.message)


if __name__ == "__main__":
    sys.exit(main())
