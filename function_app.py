import azure.functions as func
import datetime
import json
import logging
from azure.identity import DefaultAzureCredential
from azure.storage.blob import BlobServiceClient

app = func.FunctionApp()

STORAGE_ACCOUNT_NAME = "pythontest56rga5e7"
CONTAINER_NAME = "mycontainer"

@app.route(route="http1", auth_level=func.AuthLevel.ANONYMOUS)
def http1(req: func.HttpRequest) -> func.HttpResponse:
    logging.info('Python HTTP trigger function processed a request.')

    try:
        # Build blob name from current datetime
        blob_name = datetime.datetime.utcnow().strftime("%Y%m%d_%H%M%S") + ".txt"

        # Authenticate using managed identity
        credential = DefaultAzureCredential()
        blob_service_client = BlobServiceClient(
            account_url=f"https://{STORAGE_ACCOUNT_NAME}.blob.core.windows.net",
            credential=credential
        )

        # Get container client and upload
        container_client = blob_service_client.get_container_client(CONTAINER_NAME)
        content = f"File uploaded at {datetime.datetime.utcnow().isoformat()}"
        container_client.upload_blob(name=blob_name, data=content, overwrite=True)

        logging.info(f"Uploaded blob: {blob_name}")
        return func.HttpResponse(f"File '{blob_name}' uploaded successfully to container '{CONTAINER_NAME}'.", status_code=200)

    except Exception as e:
        logging.error(f"Error uploading blob: {e}")
        return func.HttpResponse(f"Error uploading blob: {e}", status_code=500)