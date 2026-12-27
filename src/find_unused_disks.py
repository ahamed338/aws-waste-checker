#!/usr/bin/env python3
"""List unattached EBS volumes in every enabled region. Read-only."""
import boto3
from botocore.exceptions import BotoCoreError, ClientError


def main():
    session = boto3.Session()
    ec2 = session.client("ec2", region_name=session.region_name or "ap-south-1")
    regions = [r["RegionName"] for r in ec2.describe_regions()["Regions"]]

    count = total_gib = failed = 0
    for region in regions:
        try:
            client = session.client("ec2", region_name=region)
            pages = client.get_paginator("describe_volumes").paginate(
                Filters=[{"Name": "status", "Values": ["available"]}]
            )
            for page in pages:
                for v in page["Volumes"]:
                    print(f"{region}  {v['VolumeId']}  {v['Size']} GiB  "
                          f"{v['VolumeType']}  created {v['CreateTime']:%Y-%m-%d}")
                    count += 1
                    total_gib += v["Size"]
        except (BotoCoreError, ClientError) as err:
            failed += 1
            print(f"{region}: could not check ({err})")

    print(f"\nFound {count} unattached volume(s), {total_gib} GiB in total.")
    if failed:
        print(f"Warning: {failed} region(s) not checked, so results are incomplete.")
    if count:
        print("Check each one is not needed (snapshot first) before deleting.")


if __name__ == "__main__":
    main()
