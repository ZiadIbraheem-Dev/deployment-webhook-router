from flask import Flask, request  # type: ignore

from Custom_Logger import custom_logger

DEPLOYMENT_API_KEY = "94374fbjdfjh3"
deployment_Logger = custom_logger("Deployment_Logger", "Deployment_Webhook_Logging.log")

deployment_app = Flask(__name__)


@deployment_app.route("/deploymentwebhook", methods=["POST"])
def deployment_hook():
    """This is the function responsible for processing the incoming data"""
    if request.headers.get("Api-key") != DEPLOYMENT_API_KEY:
        deployment_Logger.info("Unauthorized POST Request Was Recieved")
        return {"Error": "Invalid Api_key"}, 401
    proccesed_json: dict = request.get_json(silent=True)  # type: ignore
    if proccesed_json is None:
        deployment_Logger.info("Invalid JSON Was Found In A POST Request")
        return {"Error": "Invalid JSON"}, 400
    print(proccesed_json)
    try:
        if (
            proccesed_json.get("Deployment").lower() == "succeded"  # type: ignore
            or proccesed_json.get("Deployment").lower() == "failed"  # type: ignore
        ):
            deployment_Logger.info(
                "POST Request Was Recieved And Deployment Status Were Proccesed Succesfully"
            )
            return {"Success": "Deployment Status Processed"}, 200
        else:
            deployment_Logger.info(
                "POST Request Was Recieved And No Deployment Status Were Passed"
            )
            return {"Success": "However No Deployment Status Were Passed"}, 200
    except AttributeError:
        deployment_Logger.info(
            "POST Request Was Recieved And No Deployment Status Were Passed"
        )
        return {"Success": "However No Deployment Status Were Passed"}, 200


deployment_app.run()
