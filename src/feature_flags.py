import os


def convert_to_bool(envvar_input):
    return envvar_input.lower() == 'true'


# Organize feature flags that guard features (routes). See app.py
YOUTUBE_TRANSCRIBER_ENABLED = convert_to_bool(
    os.getenv("YOUTUBE_TRANSCRIBER_ENABLED", 'False'))
