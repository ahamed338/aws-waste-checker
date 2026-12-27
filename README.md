# AWS Waste Checker

Finds AWS resources you may be paying for but not using:
unattached EBS disks and unused Elastic IPs. You get a plain-English report (`report.md`).

It only reads your account. It never changes or deletes anything.

## What you need

- An AWS account you are allowed to check
- Permission for `ec2:DescribeRegions`, `ec2:DescribeVolumes`, `ec2:DescribeAddresses`

## How to use

### Option 1: AWS CloudShell (easiest, nothing to install)

1. Sign in to the AWS Console and open **CloudShell** (terminal icon at the top).
2. Choose **Actions → Upload file** and upload `src/waste_checker.py`.
3. Run `python3 waste_checker.py`
4. To keep the report, choose **Actions → Download file** and enter `report.md`.

### Option 2: Your own computer (macOS / Linux)

Needs Python 3, and the AWS CLI signed in (`aws configure` or `aws configure sso`).
Run these in the project folder:

    python3 -m venv .venv
    source .venv/bin/activate
    pip install boto3
    python3 src/waste_checker.py

### No AWS account? Try the demo

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    python3 tests/test_with_moto.py

## Before you delete anything

Confirm with the owner that each item is unused. Snapshot disks first.
The report contains your resource details, so share it carefully.

## Status

Tested against a simulated AWS (moto), not yet a real account.
