# AWS Waste Checker

A small read-only tool that lists unattached EBS volumes and unused Elastic IPs across your enabled AWS regions.

## Status

- Week 1 (done): find unattached EBS volumes
- Week 2 (done): find unused Elastic IPs
- Week 3 (done): plain-English report
- Next: idle load balancers

Tested only against a simulated AWS (moto), not yet a real account.

## Project layout

    src/waste_checker.py       the checker
    tests/test_with_moto.py    runs the checker against fake resources
    requirements.txt           Python packages

## Run the test (no AWS account needed)

macOS / Linux:

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    python3 tests/test_with_moto.py

Expected: 2 fake volumes and 1 fake IP, saved to report.md.

## Run against real AWS

Needs configured credentials with `ec2:DescribeRegions`, `ec2:DescribeVolumes` and `ec2:DescribeAddresses`.

    python3 src/waste_checker.py

Check each item is not needed before deleting or releasing it.
