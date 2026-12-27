# ops-scripts

Bash and Python (boto3) automation scripts

## What it does

| Script | Purpose | Changes AWS? |
|---|---|---|
| `boto3/01_s3_list.py` | List all S3 buckets | No |
| `boto3/02_s3_create.py` | Create an S3 bucket | **Yes** |
| `boto3/03_s3_delete.py` | Delete an S3 bucket (it must be empty) | **Yes** |

## Architecture

- `boto3/`: AWS scripts using boto3
- `python/`: other Python scripts
- `bash/`: shell scripts
- `tests/`: tests, run against a fake AWS (moto)
- `.github/workflows/ci.yml`: lint and tests on pull requests and pushes to `main`

## How to run

On Ubuntu, creating a venv needs `sudo apt install python3-venv`.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt

python boto3/01_s3_list.py   # needs AWS credentials
```

Checks (no AWS account needed):

```bash
ruff check .
pytest
```

## Design decisions

- Credentials come from the standard AWS config, never from code.
- Tests use moto, so they never touch a real account.

## Cost notes

Listing buckets costs a tiny fraction of a cent per request. Scripts that create resources should note their cost here.
