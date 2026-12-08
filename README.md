# Countdown Timer

![Python](https://img.shields.io/badge/Python-3.8%2B-blue) ![License](https://img.shields.io/badge/License-MIT-green) ![CLI](https://img.shields.io/badge/Type-CLI-orange)

Count down for a set duration or to a target date/time, with a live remaining-time display and a message at the end.

## Features
- Count down a duration like `10s`, `2m30s` or `1h15m`
- Count down to a date/time, e.g. New Year
- Custom end message with `--message`
- Stop cleanly with Ctrl+C

## How to Run
```bash
python3 countdown_timer.py --duration 10s
python3 countdown_timer.py --duration 2m30s --message "Tea is ready!"
python3 countdown_timer.py --to "2027-01-01 00:00"
```

## Example output
```
Counting down 00:10...
Remaining: 00:09
Time's up! 🎉
```

## Author
Shabd Vyas
