import urllib.request
import json
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Request data goes here
# The example below assumes JSON formatting which may be updated
# depending on the format your endpoint expects.
# More information can be found here:
# https://docs.microsoft.com/azure/machine-learning/how-to-deploy-advanced-entry-script
data = {
    "input_data": {
        "columns": [
            "PassengerId",
            "Pclass",
            "Name",
            "Sex",
            "Age",
            "SibSp",
            "Parch",
            "Ticket",
            "Fare",
            "Cabin",
            "Embarked"
        ],
        "index": [0, 1, 2],
        "data": [
            [1, 3, "Braund, Mr. Owen Harris", "male", 22, 1, 0, "A/5 21171", 7.25, None, "S"],
            [2, 1, "Cumings, Mrs. John Bradley", "female", 38, 1, 0, "PC 17599", 71.2833, "C85", "C"],
            [3, 3, "Heikkinen, Miss. Laina", "female", 26, 0, 0, "STON/O2. 3101282", 7.925, None, "S"]
        ]
    },
    "params": {}
}
body = str.encode(json.dumps(data))

# Load URL and API key from environment variables
url = os.getenv('AZURE_ML_ENDPOINT_URL')
api_key = os.getenv('AZURE_ML_API_KEY')

if not url:
    raise Exception("AZURE_ML_ENDPOINT_URL environment variable is not set")
if not api_key:
    raise Exception("AZURE_ML_API_KEY environment variable is not set")


headers = {'Content-Type':'application/json', 'Accept': 'application/json', 'Authorization':('Bearer '+ api_key)}

req = urllib.request.Request(url, body, headers)

try:
    response = urllib.request.urlopen(req)

    result = response.read()
    print(result)
except urllib.error.HTTPError as error:
    print("The request failed with status code: " + str(error.code))

    # Print the headers - they include the requert ID and the timestamp, which are useful for debugging the failure
    print(error.info())
    print(error.read().decode("utf8", 'ignore'))