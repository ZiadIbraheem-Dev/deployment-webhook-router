from flask import Flask, request

DEPLOYMENT_API_KEY = "94374fbjdfjh3"
deployment_app = Flask(__name__)


@deployment_app.route("/deploymentwebhook", methods=["POST"])
def deployment_hook():
    """This is the function responsible for processing the incoming data"""
    if request.headers.get("Api-key") != DEPLOYMENT_API_KEY:
        return {"Error": "Invalid Api_key"}, 401
    proccesed_json: dict = request.get_json(silent=True)
    if proccesed_json is None:
        return {"Error": "Invalid JSON"}, 400
    print(proccesed_json)
    try:
        if (
            proccesed_json.get("Deployment").lower() == "succeded"
            or proccesed_json.get("Deployment").lower() == "failed"
        ):
            return {"Success": "Deployment Status Processed"}, 200
        else:
            return {"Success": "However No Deployment Status Were Passed"}, 200
    except AttributeError:
        return {"Success": "However No Deployment Status Were Passed"}, 200


deployment_app.run()
