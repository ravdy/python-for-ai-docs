# TODO: Show informational messages as well as warnings.
# Replace the placeholder in the code below.
import logging, sys
logging.basicConfig(level=..., format="%(levelname)s %(message)s", stream=sys.stdout)
logging.info("started")
logging.warning("slow response")
