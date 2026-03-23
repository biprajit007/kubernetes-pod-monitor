# Kubernetes Pod Monitor

Queries pod state and restart counts from a namespace.

## Features
- Uses `kubectl` JSON output
- Highlights phases and restart counts
- Namespace parameter

## Usage
```bash
python3 monitor.py kube-system
```

## Disclaimer
Requires a working kubeconfig and `kubectl` access.
