import os
import zipfile
import requests


def download_vectorstore():

    if os.path.exists("vectorstore"):
        print("Vectorstore already exists")
        return

    url = os.getenv("VECTORSTORE_URL")

    print("Downloading vectorstore...")

    response = requests.get(
        url,
        stream=True,
        timeout=300
    )

    response.raise_for_status()

    with open(
        "vectorstore.zip",
        "wb"
    ) as f:

        for chunk in response.iter_content(
            chunk_size=8192
        ):
            f.write(chunk)

    print("Extracting vectorstore...")

    with zipfile.ZipFile(
        "vectorstore.zip",
        "r"
    ) as zip_ref:

        zip_ref.extractall(".")

    os.remove("vectorstore.zip")

    print("Vectorstore ready")