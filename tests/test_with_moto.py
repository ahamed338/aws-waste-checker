#!/usr/bin/env python3
"""Run waste_checker.py against a fake AWS. No account needed."""
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

# Dummy values, so your real AWS credentials are never used
os.environ.update(AWS_ACCESS_KEY_ID="test", AWS_SECRET_ACCESS_KEY="test",
                  AWS_SESSION_TOKEN="test", AWS_DEFAULT_REGION="ap-south-1")
os.environ.pop("AWS_PROFILE", None)

import boto3
from moto import mock_aws

import waste_checker

with mock_aws():
    ec2 = boto3.client("ec2", region_name="ap-south-1")
    for size in (1, 20):
        ec2.create_volume(AvailabilityZone="ap-south-1a", Size=size, VolumeType="gp3")
    ec2.allocate_address(Domain="vpc")
    waste_checker.main()
