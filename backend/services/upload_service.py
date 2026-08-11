import os

from tools.data_profiler import profile_dataset


UPLOAD_DIR = "data/uploads"


def save_and_profile(file):

    os.makedirs(
        UPLOAD_DIR,
        exist_ok=True
    )

    file_path = os.path.join(
        UPLOAD_DIR,
        file.filename
    )

    with open(file_path, "wb") as buffer:

        buffer.write(
            file.file.read()
        )

    profile = profile_dataset(
        file_path
    )

    return {

        "filename": file.filename,

        "profile": profile
    }