
# AWS Cost Optimization Using Event-Driven Serverless Architecture

## Project Overview
This project aims to reduce unnecessary AWS storage costs by identifying and cleaning up eligible unused Amazon EBS snapshots using an event-driven serverless architecture.

## Problem Statement
Amazon EBS snapshots are used to back up data from EBS volumes. Unnecessary snapshots may remain in an AWS account and increase storage costs.

Manually identifying and managing these snapshots can be time-consuming.

## Proposed Solution
This project uses AWS Lambda, Amazon EventBridge, Python Boto3, IAM, and Amazon CloudWatch to automate snapshot inspection and eligible cleanup.

## AWS Services Used
- Amazon EC2 – Virtual server.
- Amazon EBS – Block storage.
- EBS Snapshots – Data backups.
- AWS Lambda – Runs Python code without managing servers.
- Amazon EventBridge – Triggers Lambda on a schedule.
- AWS IAM – Manages permissions.
- Amazon CloudWatch – Monitors execution logs.
- Python Boto3 – Communicates with AWS services.

## Architecture Flow

EC2 Instance
    ↓
EBS Volume
    ↓
EBS Snapshot
    ↓
Amazon EventBridge
    ↓
AWS Lambda (Python + Boto3)
    ↓
Snapshot Inspection and Validation
    ↓
Eligible Snapshot Cleanup
    ↓
CloudWatch Monitoring

## Current Implementation
- Created an AWS Lambda Python starter function.
- Added Boto3 EC2 client.
- Implemented EBS snapshot listing.
- Added basic execution logging.

## Future Enhancements
- Identify snapshots eligible for cleanup.
- Add snapshot age and tag-based validation.
- Implement dry-run mode.
- Add safe deletion with proper approval rules.
- Configure scheduled execution using EventBridge.
- Add CloudWatch monitoring and alarms.

## How It Works
1. EventBridge triggers the Lambda function on a schedule.
2. Lambda executes the Python handler.
3. Boto3 communicates with Amazon EC2.
4. The function retrieves EBS snapshot information.
5. Snapshots are validated against cleanup rules.
6. Only approved snapshots are eligible for deletion.
7. CloudWatch stores execution logs.

## Technologies
Python | AWS Lambda | Amazon EC2 | Amazon EBS | EventBridge | IAM | CloudWatch | Boto3

## Author
Harsha Vardhan Sai
