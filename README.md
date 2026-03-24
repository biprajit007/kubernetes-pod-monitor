# kubernetes-pod-monitor

A Python script that shells out to kubectl, reads pod JSON for a namespace, and prints each pod phase with its total restart count.

## Key features

- Namespace argument with default=default
- Reads pod data from kubectl get pods -o json
- Summarizes phase and restart counts

## Project structure

- `monitor.py` — kubectl wrapper and output formatter

## Requirements

- Python 3.9+
- kubectl configured with access to the cluster

## Setup

```bash
git clone https://github.com/biprajit007/kubernetes-pod-monitor.git
cd kubernetes-pod-monitor
```

## Usage

### Monitor the default namespace

```bash
python3 monitor.py
```

### Monitor another namespace

```bash
python3 monitor.py kube-system
```

## Sample output

```text
nginx-abc123	phase=Running	restarts=0
```

## Limitations / next improvements

- No watch mode, filtering, or structured output
- Requires kubectl to be installed and already authenticated
