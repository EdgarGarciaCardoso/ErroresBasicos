import sentry_sdk
from sentry_sdk.integrations.flask import FlaskIntegration
sentry_sdk.init(dsn='Tu_DSN', integrations=[FlaskIntegration()])

import logging
file_handler = logging.FileHandler('errors.log')
file_handler.setLevel(loggin.ERROR)
app.longer.addHandler(file_handler)