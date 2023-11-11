# Inspired by https://shay-palachy.medium.com/temp-environment-variables-for-pytest-7253230bd777
TEMP_ENV_VARS = {
    'app_name': 'NMC Fast API Starter Test App',
    'environment': 'test',
    'info_router_enabled': 'True',
    'slack_webhook_endpoint': 'hello',
    'service_gateway_access_token': 'test123'
}

ENV_VARS_TO_SUSPEND = [
    'DATABRICKS_TOKEN',
]
