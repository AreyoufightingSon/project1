# DevPilot

A lightweight, dependency-free Python toolkit for developer productivity.

## Features

- Detect Git repositories.
- Identify the current branch.
- Detect uncommitted changes.
- Find the configured origin remote.
- Display the latest commit.
- Handle invalid and missing directories.

## Requirements

- Python 3.10+
- Git

## Installation

    git clone https://github.com/AreyoufightingSon/project1.git
    cd project1
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -e .

## Usage

    devpilot check .

To inspect another repository:

    devpilot check /path/to/repository

## Run tests

    python3 -m unittest discover -s tests -v

## Roadmap

- [x] Git repository health checker
- [x] Command-line interface
- [x] Automated tests
- [ ] Project structure analyzer
- [ ] Dependency inspection
- [ ] README quality checks
- [ ] Machine-readable reports

## Contributing

Bug reports, suggestions, and contributions are welcome.

## License

MIT
