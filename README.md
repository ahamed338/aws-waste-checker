# AWS Waste Checker

A small read-only tool that lists unattached EBS volumes across your enabled AWS regions.

## Status

- Week 1 (done): find unattached EBS volumes
- Week 2 (next): find unused IP addresses
- Later: idle load balancers, plain-English report

Tested only against a simulated AWS (moto), not yet a real account.

## Project layout

    src/find_unused_disks.py   the checker
    tests/test_with_moto.py    runs the checker against fake disks
    requirements.txt           Python packages

## Run the test (no AWS account needed)

macOS / Linux:

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    python3 tests/test_with_moto.py

Expected: 2 fake volumes, 21 GiB in total.

## Run against real AWS

Needs configured credentials with `ec2:DescribeRegions` and `ec2:DescribeVolumes`.

    python3 src/find_unused_disks.py

Check each volume is not needed, and snapshot it, before deleting.