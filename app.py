from flask import Flask, jsonify
import psutil
import datetime
import logging
import boto3
import json
import os
import time
import threading

app = Flask(__name__)

# Logging configuration
logging.basicConfig(
    filename="monitoring.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# AWS Configuration
AWS_REGION = "ap-south-1"

SNS_TOPIC_ARN = (
    "arn:aws:sns:ap-south-1:790400775174:"
    "AI-Cloud-Monitoring-Alerts"
)

MODEL_ID = os.getenv("BEDROCK_MODEL_ID")

# Monitoring thresholds
CPU_THRESHOLD = 80
MEMORY_THRESHOLD = 80
DISK_THRESHOLD = 80

# Alert cooldown: 30 minutes
ALERT_COOLDOWN = 1800

# AWS clients
bedrock = boto3.client(
    "bedrock-runtime",
    region_name=AWS_REGION
)

sns = boto3.client(
    "sns",
    region_name=AWS_REGION
)

# Store last alert timestamps
last_alert_time = {}

# Thread lock for alert management
alert_lock = threading.Lock()


def send_sns_alert(metric_name, value, threshold):

    current_time = time.time()

    with alert_lock:

        previous_alert = last_alert_time.get(metric_name, 0)

        if current_time - previous_alert < ALERT_COOLDOWN:
            logging.info(
                f"{metric_name} alert skipped due to cooldown"
            )
            return False

        # Record time before publishing to prevent duplicate attempts
        last_alert_time[metric_name] = current_time

    message = f"""
AI CLOUD MONITORING ALERT

Infrastructure Metric: {metric_name}
Current Usage: {value}%
Threshold: {threshold}%

Status: CRITICAL

Please investigate your AWS EC2 instance.

Region: {AWS_REGION}
Time: {datetime.datetime.now()}
"""

    try:

        sns.publish(
            TopicArn=SNS_TOPIC_ARN,
            Subject=f"EC2 Alert: High {metric_name} Usage",
            Message=message
        )

        logging.warning(
            f"SNS alert sent: {metric_name} = {value}%"
        )

        return True

    except Exception:

        with alert_lock:
            last_alert_time.pop(metric_name, None)

        logging.exception("SNS notification failed")
        return False


def check_thresholds(metrics):

    thresholds = {
        "CPU": (metrics["cpu_usage"], CPU_THRESHOLD),
        "Memory": (metrics["memory_usage"], MEMORY_THRESHOLD),
        "Disk": (metrics["disk_usage"], DISK_THRESHOLD)
    }

    for metric_name, (value, threshold) in thresholds.items():

        if value > threshold:

            send_sns_alert(
                metric_name,
                value,
                threshold
            )


def collect_metrics():

    metrics = {
        "timestamp": str(datetime.datetime.now()),
        "cpu_usage": psutil.cpu_percent(interval=1),
        "memory_usage": psutil.virtual_memory().percent,
        "disk_usage": psutil.disk_usage("/").percent
    }

    # Automatically check thresholds
    check_thresholds(metrics)

    return metrics


@app.route("/")
def home():

    return "AI Cloud Monitoring System is Running!"


@app.route("/health")
def health():

    result = collect_metrics()
    result["status"] = "Healthy"

    logging.info(result)

    return jsonify(result)


@app.route("/ai-analysis")
def ai_analysis():

    try:

        metrics = collect_metrics()

        if not MODEL_ID:
            raise ValueError(
                "BEDROCK_MODEL_ID environment variable is missing"
            )

        prompt = f"""
        You are an AWS Cloud Monitoring Assistant.

        Analyze these EC2 server metrics:

        CPU Usage: {metrics['cpu_usage']}%
        Memory Usage: {metrics['memory_usage']}%
        Disk Usage: {metrics['disk_usage']}%

        Provide:
        1. Infrastructure risks.
        2. Server health classification: Healthy, Warning, or Critical.
        3. Immediate troubleshooting actions.
        4. Preventive recommendations.
        """

        response = bedrock.invoke_model(
            modelId=MODEL_ID,
            contentType="application/json",
            accept="application/json",
            body=json.dumps({
                "anthropic_version": "bedrock-2023-05-31",
                "max_tokens": 700,
                "messages": [
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            })
        )

        response_body = json.loads(
            response["body"].read()
        )

        ai_report = response_body["content"][0]["text"]

        logging.info("AI analysis generated successfully")

        return jsonify({
            "metrics": metrics,
            "ai_analysis": ai_report
        })

    except Exception as e:

        logging.exception("AI analysis failed")

        return jsonify({
            "error": str(e)
        }), 500


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000
    )
