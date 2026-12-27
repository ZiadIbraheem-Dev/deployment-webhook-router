import sqlite3

from flask import Flask, request

from custom_logger import custom_logger

DEPLOYMENT_API_KEY = "94374fbjdfjh3"
deployment_logger = custom_logger("deployment_logger", "deployment_webhook_logging.log")
deployment_app = Flask(__name__)


@deployment_app.route("/deploymentwebhook", methods=["POST"])  # type: ignore
def deployment_hook():
    """This is the function responsible for processing the incoming data"""
    if request.headers.get("Api-key") != DEPLOYMENT_API_KEY:
        deployment_logger.info("Unauthorized POST Request Was Recieved")
        return {"Error": "Invalid Api_key"}, 401
    conn = sqlite3.connect("deployment_database.db")
    cursor = conn.cursor()
    cursor.execute(
        """CREATE TABLE IF NOT EXISTS Deployment_stats (Deployment_Status TEXT, Troops_Deployed INTEGER, Deployed_Commander TEXT)"""
    )
    conn.commit()
    proccesed_json: dict = request.get_json(silent=True)  # type: ignore
    if proccesed_json is None:
        deployment_logger.info("Invalid JSON Was Found In A POST Request")
        return {"Error": "Invalid JSON"}, 400
    print(proccesed_json)
    try:
        if proccesed_json["Deployment"].lower() == "failed":
            deployment_logger.info(
                "POST Request Was Recieved And Failed Deployment Status Were Passed"
            )
            return {"Success": "Failed Deployment Status Were Passed"}, 200
        elif proccesed_json["Deployment"].lower() == "succeeded":
            troops_deployed = proccesed_json.get("Troops Deployed", 0)
            deployed_commander = proccesed_json.get("Deployed Commander", None)
            if (type(troops_deployed) != int or type(troops_deployed) == bool) or troops_deployed < 0:
                raise ValueError
            if type(deployed_commander) != str and deployed_commander is not None:
                raise ValueError
            if (troops_deployed or troops_deployed == 0) and (deployed_commander or deployed_commander == ""):
                cursor.execute(
                    """INSERT INTO Deployment_stats VALUES (?,?,?)""",
                    ("succeeded", troops_deployed, deployed_commander),
                )
                deployment_logger.info("Full Deployment Stats Were Passed")

                return {"Success": "Full Deployment Stats Were Passed"}, 200
            elif troops_deployed or troops_deployed == 0:
                cursor.execute(
                    """INSERT INTO Deployment_stats VALUES (?,?,?)""",
                    ("succeeded", troops_deployed, None),
                )
                deployment_logger.info(
                    "Deployment Status And Troops Deployed Were Passed"
                )

                return {
                    "Success": "Deployemnt Status And Troops Deployed Were Passed"
                }, 200
        else:
            deployment_logger.info("Bad Request Was Recieved")

            return {"Error": "Bad Request"}, 400
    except KeyError:
        deployment_logger.info(
            "POST Request Was Recieved And No Deployment Status Were Passed"
        )
        return {"Success": "However No Deployment Status Were Passed"}, 200
    except AttributeError:
        deployment_logger.info(
            "Bad Request Was Recieved; Deployemnt Status Wasn't Recieved Correctly"
        )
        return {"Error": "Bad Request"}, 400
    except ValueError:
        deployment_logger.info("Bad Request Was Recieved; A Invalid Value Was Recieved")
        return {"Error":"Bad Request"},400
    finally:
        conn.commit()
        conn.close()


deployment_app.run()
