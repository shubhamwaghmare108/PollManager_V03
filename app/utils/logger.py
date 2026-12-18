import os

import logging


# =====================================
# Create Logs Directory
# =====================================

LOG_DIR = "app/logs"


os.makedirs(

    LOG_DIR,

    exist_ok=True
)


# =====================================
# Log File Path
# =====================================

LOG_FILE = os.path.join(

    LOG_DIR,

    "app.log"
)


# =====================================
# Logger Configuration
# =====================================

LOG_FORMAT = (

    "%(asctime)s | "

    "%(levelname)s | "

    "%(message)s"
)


handlers = [

    logging.StreamHandler()
]


try:

    handlers.insert(
        0,
        logging.FileHandler(
            LOG_FILE
        )
    )

except OSError as error:

    logging.warning(
        "File logging disabled: %s",
        error
    )


logging.basicConfig(

    level=logging.INFO,

    format=LOG_FORMAT,

    handlers=handlers
)


# =====================================
# Logger Object
# =====================================

logger = logging.getLogger(
    "election_app"
)
