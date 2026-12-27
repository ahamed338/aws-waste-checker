#!/usr/bin/env python3
"""Find unattached EBS volumes and unused Elastic IPs. Read-only on AWS."""
from datetime import date

import boto3
from botocore.exceptions import BotoCoreError, ClientError, NoCredentialsError


def find_disks(client, region):
    pages = client.get_paginator("describe_volumes").paginate(
        Filters=[{"Name": "status", "Values": ["available"]}])
    return [f"{region}: {v['VolumeId']} ({v['Size']} GiB, {v['VolumeType']})"
            for page in pages for v in page["Volumes"]]


def find_ips(client, region):
    return [f"{region}: {a['PublicIp']}"
            for a in client.describe_addresses()["Addresses"]
            if not a.get("AssociationId") and not a.get("InstanceId")]


def section(title, why, action, items):
    lines = [f"## {title}: {len(items)}", "", why, "", f"**What to do:** {action}", ""]
    return lines + [f"- {i}" for i in items] + [""]


def main(report_path="report.md"):
    session = boto3.Session()
    ec2 = session.client("ec2", region_name=session.region_name or "ap-south-1")
    disks, ips, errors = [], [], []

    try:
        regions = [r["RegionName"] for r in ec2.describe_regions()["Regions"]]
    except NoCredentialsError:
        raise SystemExit("Not signed in to AWS. See 'How to use' in the README.")
    except (BotoCoreError, ClientError) as err:
        raise SystemExit(f"Could not connect to AWS: {err}")

    for region in regions:
        client = session.client("ec2", region_name=region)
        for check, found in ((find_disks, disks), (find_ips, ips)):
            try:
                found.extend(check(client, region))
            except (BotoCoreError, ClientError) as err:
                errors.append(f"{region} {check.__name__}: {err}")

    lines = [f"# AWS Waste Report, {date.today()}", ""]
    lines += section("Unattached disks",
                     "These disks are not attached to any server but are still billed.",
                     "Confirm with the owner, take a snapshot, then delete.", disks)
    lines += section("Unused Elastic IPs",
                     "These public IP addresses are not in use but are still billed.",
                     "Check nothing (such as DNS) depends on them, then release.", ips)
    if errors:
        lines += ["## Incomplete: some checks failed", ""] + [f"- {e}" for e in errors]

    text = "\n".join(lines)
    with open(report_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print(f"Saved to {report_path}")


if __name__ == "__main__":
    main()
