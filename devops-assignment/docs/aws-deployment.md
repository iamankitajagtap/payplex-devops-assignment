# AWS Deployment Approach

## Selected runtime: EC2 + Docker

EC2 is selected because it is straightforward for a small containerized application and demonstrates the image deployment flow without requiring an EKS cluster.

## Architecture

```mermaid
flowchart LR
    A[GitHub Repository] --> B[GitHub Actions]
    B --> C[Build and Test Docker Image]
    C --> D[Amazon ECR]
    D --> E[Amazon EC2]
    E --> F[Docker Container]
    F --> G[User via HTTP]
```

## Image flow and deployment

1. A developer pushes code to the GitHub repository.
2. GitHub Actions checks out the code, installs dependencies, runs automated tests and builds the Docker image.
3. For AWS publishing, configure GitHub Actions OIDC federation with an AWS IAM role. Grant only the required ECR permissions; do not store long-lived AWS access keys in GitHub.
4. The workflow authenticates to Amazon ECR, tags the image with the commit SHA and pushes it to the ECR repository.
5. Attach an EC2 instance profile IAM role with permission to pull images from the selected ECR repository.
6. On the EC2 instance, install Docker, authenticate to ECR using the AWS CLI and pull the image:
   ```bash
   aws ecr get-login-password --region ap-south-1 | docker login --username AWS --password-stdin ACCOUNT_ID.dkr.ecr.ap-south-1.amazonaws.com
   docker pull ACCOUNT_ID.dkr.ecr.ap-south-1.amazonaws.com/devops-assignment:IMAGE_TAG
   docker run -d --name devops-assignment -p 80:5000 -e APP_MESSAGE="Hello from AWS" ACCOUNT_ID.dkr.ecr.ap-south-1.amazonaws.com/devops-assignment:IMAGE_TAG
   ```
   Replace `ACCOUNT_ID` and `IMAGE_TAG` with actual values.

## AWS services and networking

- **IAM:** GitHub Actions uses an OIDC-assumed role to push to ECR. EC2 uses an instance profile role to pull from ECR. Apply least-privilege permissions.
- **VPC:** EC2 runs inside a VPC subnet. A public subnet and Internet Gateway can provide internet access where appropriate.
- **Security Group:** Allow inbound TCP 80 only from intended client IP ranges. Allow required outbound traffic for ECR and updates. Do not expose SSH to the whole internet; restrict TCP 22 to an administrator IP or use Systems Manager.
- **Amazon ECR:** Private container image registry used to store versioned Docker images.
- **Application access:** Users access the app through the EC2 public address on HTTP port 80. For production, use an Application Load Balancer and HTTPS.
- **CloudWatch:** Send application and system logs to CloudWatch Logs. Monitor EC2 CPU and status checks with CloudWatch metrics and alarms.

## Notes

This is a documented implementation approach. Actual AWS resources are not required for this assignment.
