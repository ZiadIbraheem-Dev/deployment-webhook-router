# This File Is A Test File For Deployment(Webhook).py
import sys

import requests as req  # type: ignore

try:
    deployment_response = req.post(
        "http://127.0.0.1:5000/deploymentwebhook",
        headers={"Api-key": "94374fbjdfjh3"},
        json={
            "Deployment": "succeeded",
            "Troops Deployed": 109000,
            "Deployed Commander": "Sun Tzu",
        },
        timeout=3,
    )
except req.exceptions.Timeout:
    print("Timeout Happened | Server Took Too Long To Respond")
    sys.exit(1)
print(deployment_response.status_code)
print(deployment_response.text)
