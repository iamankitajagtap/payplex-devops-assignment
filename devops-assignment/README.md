# DevOps Engineer Assignment

A small Flask HTTP application prepared for Docker, GitHub Actions CI, local Kubernetes and a documented AWS deployment approach.

## Project structure

```text
app/                    Flask application
tests/                  Automated tests
Dockerfile              Container build instructions
.dockerignore           Docker build exclusions
.github/workflows/ci.yml GitHub Actions pipeline
k8s/                    Kubernetes Deployment, Service and ConfigMap
docs/                   AWS and Linux/networking documentation
```

## Prerequisites

- Python 3.12+
- Docker Desktop
- Git
- Optional for Kubernetes: Minikube or Kind and kubectl

## Run locally

```bash
python -m venv .venv
```

Windows PowerShell:
```powershell
.\.venv\Scripts\Activate.ps1
```

macOS/Linux:
```bash
source .venv/bin/activate
```

Install dependencies and start the app:
```bash
pip install -r requirements.txt
python -m app.main
```

Open `http://127.0.0.1:5000/` and `http://127.0.0.1:5000/health`.

Configure the response using an environment variable:

Windows PowerShell:
```powershell
$env:APP_MESSAGE="Hello from my machine"
python -m app.main
```

macOS/Linux:
```bash
APP_MESSAGE="Hello from my machine" python -m app.main
```

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Build and run with Docker

```bash
docker build -t devops-assignment:latest .
docker run -d --name devops-assignment -p 8080:5000 -e APP_MESSAGE="Hello from Docker" devops-assignment:latest
```

Test at `http://127.0.0.1:8080/health`. View logs with `docker logs -f devops-assignment`. Stop/remove with:
```bash
docker rm -f devops-assignment
```

## Deploy to Kubernetes (Minikube)

Build the image, then make it available to Minikube:
```bash
docker build -t devops-assignment:latest .
minikube image load devops-assignment:latest
kubectl apply -f k8s/configmap.yaml
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
kubectl get pods
kubectl get svc
```

Access the application:
```bash
minikube service devops-assignment-service --url
```

For Kind, load the image with `kind load docker-image devops-assignment:latest` instead of the Minikube image-load command.

## GitHub Actions

The workflow at `.github/workflows/ci.yml` runs on pushes and pull requests targeting `main`. It checks out the repository, installs Python dependencies, runs unit tests and builds the Docker image. The workflow fails if tests or the Docker build fail.

## AWS deployment

See [docs/aws-deployment.md](docs/aws-deployment.md) for the GitHub → GitHub Actions → Docker image → Amazon ECR → EC2 + Docker approach.

## Linux and networking

See [docs/linux-networking.md](docs/linux-networking.md) for operating-system commands and networking concepts.
