# AI-Powered Cloud Monitoring and Incident Management System

An AWS-based cloud monitoring project that collects EC2 server resource metrics, displays infrastructure health through a Streamlit dashboard, uses Amazon Bedrock AI to analyze infrastructure conditions, and sends email notifications through Amazon SNS when resource usage exceeds configured thresholds.

## Project Overview

This project demonstrates how cloud monitoring, AI-powered analysis, and notification services can be integrated to help identify and investigate infrastructure issues.

The application monitors:
- CPU utilization
- Memory utilization
- Disk utilization

It provides a dashboard for viewing server metrics and an AI analysis feature that generates infrastructure health insights and recommendations.

## Architecture

```mermaid
flowchart TD
    A[Amazon EC2 - Ubuntu] --> B[Python Flask Application]
    B --> C[Psutil - System Metrics]
    C --> D[CPU / Memory / Disk]
    B --> E[Amazon CloudWatch]
    E --> F[CloudWatch Logs]
    E --> G[Custom Metrics]
    B --> H[Amazon Bedrock - Claude Haiku 4.5]
    H --> I[AI Infrastructure Analysis]
    B --> J[Amazon SNS]
    J --> K[Email Notifications]
    L[Streamlit Dashboard] --> B
    M[User Browser] --> N[Nginx Reverse Proxy]
    N --> L
```

## Technologies Used

| Category | Technologies |
|---|---|
| Cloud Platform | AWS |
| Compute | Amazon EC2 |
| Operating System | Ubuntu 24.04 |
| Programming Language | Python |
| Backend | Flask, Gunicorn |
| Dashboard | Streamlit |
| Visualization | Plotly, Pandas |
| AI Service | Amazon Bedrock - Claude Haiku 4.5 |
| Monitoring | Amazon CloudWatch |
| Notifications | Amazon SNS |
| Web Server | Nginx |
| AWS SDK | Boto3 |
| Version Control | Git, GitHub |

## Key Features

### 1. Infrastructure Monitoring
- Collects CPU, memory, and disk utilization using Psutil.
- Displays current resource usage on the dashboard.
- Uses configurable thresholds to identify high resource utilization.

### 2. CloudWatch Integration
- Sends application logs to Amazon CloudWatch Logs.
- Publishes memory and disk utilization as custom CloudWatch metrics.
- Uses the CloudWatch Agent for metric and log collection.

### 3. AI-Powered Infrastructure Analysis
- Integrates Amazon Bedrock with Claude Haiku 4.5.
- Analyzes infrastructure metrics and relevant monitoring information.
- Generates infrastructure health insights, potential risks, and recommended actions.

### 4. Email Notifications
- Integrates Amazon SNS for email notifications.
- Sends notifications when CPU, memory, or disk utilization exceeds configured thresholds.
- Implements a 30-minute alert cooldown to reduce repeated notifications.

### 5. Interactive Dashboard
- Built using Streamlit.
- Displays CPU, memory, and disk utilization.
- Uses Plotly gauges for visualization.
- Provides an option to request AI-generated infrastructure analysis.

## AWS Services Configuration

The project uses the following AWS services:

- **Amazon EC2:** Hosts the Flask application and Streamlit dashboard.
- **Amazon CloudWatch:** Stores application logs and custom resource metrics.
- **Amazon Bedrock:** Provides AI-powered infrastructure analysis.
- **Amazon SNS:** Sends email notifications.
- **AWS IAM:** Provides permissions to access AWS services.

An EC2 IAM role is used to grant the application access to the required AWS services.

## Project Structure

```text
AI-Cloud-Monitoring/
│
├── app.py
├── ai_analysis.py
├── dashboard.py
├── test_ai.py
├── requirements.txt
├── .gitignore
└── README.md
```

| File | Description |
|---|---|
| app.py | Flask backend, system metrics collection, SNS alerts, and application routes |
| ai_analysis.py | AI analysis functionality |
| dashboard.py | Streamlit monitoring dashboard |
| test_ai.py | AI-related test script |
| requirements.txt | Python dependencies |
| .gitignore | Excludes generated files and sensitive configuration |

## Deployment Overview

1. Launch an Ubuntu EC2 instance.
2. Configure the EC2 security group.
3. Install Python, pip, and Nginx.
4. Clone the GitHub repository.
5. Create a Python virtual environment.
6. Install dependencies using requirements.txt.
7. Configure the EC2 IAM role.
8. Configure Amazon Bedrock access and the model ID.
9. Configure the Amazon SNS topic and email subscription.
10. Configure the CloudWatch Agent.
11. Run Flask using Gunicorn and configure it as a systemd service.
12. Run Streamlit as a systemd service.
13. Configure Nginx as a reverse proxy.
14. Access the dashboard through the EC2 public endpoint.

## Installation

Clone the repository:

```bash
git clone https://github.com/akasiviswanathan41-cpu/AI-Powered-Cloud-Monitoring.git
cd AI-Powered-Cloud-Monitoring
```

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure the required AWS IAM permissions and application environment variables before starting the application.

The Bedrock model ID is configured through:

BEDROCK_MODEL_ID=your-bedrock-model-id

Do not commit AWS credentials, environment files, private keys, or access tokens to GitHub.

Application Access

The deployed dashboard is accessed through the EC2 public IP address using Nginx on port 80.

The Flask backend runs locally on port 5000, while Streamlit runs locally on port 8501.

Testing

The project includes an AI-related test script:

python test_ai.py

Check the Flask health endpoint:

curl http://127.0.0.1:5000/health

Check application services:

sudo systemctl status ai-cloud-monitoring
sudo systemctl status ai-cloud-dashboard
sudo systemctl status nginx

Monitoring Limitation

Threshold checks are currently triggered when relevant application endpoints are accessed. A separate background monitoring scheduler has not yet been configured for continuous periodic checks.

Future Enhancements

Background periodic monitoring.

CloudWatch alarms.

Historical metric storage.

Incident history and reporting.

Role-based dashboard access.

Additional infrastructure monitoring capabilities.

Author

Kasiviswanathan A

B.Tech - Artificial Intelligence and Data Science

GitHub: https://github.com/akasiviswanathan41-cpu
