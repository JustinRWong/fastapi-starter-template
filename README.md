# Fast API Starter Template

Fast API Routers are the equivalent of Flask Blueprints

Route responses can have customized Request and Response classes. These classes are enforced by pydantic and automatically populates the Swagger UI to explicitly define allowable JSON request and responses.

Fast API Setting is the equivalent of Flask Config.

## Getting Started

Set up your virtual environment with `virtualenv venv` and `source venv/bin/activate`.

Similar to Flask, pip install the requirements file and run the `start_local.sh`.

```
pip install -r requirements.txt
./start_local.sh
```

Visit http://localhost:8080 to verify the healthcheck.

Visit http://localhost:8080/docs or http://localhost:8080/redocs for the documentation page.

# References

- https://fastapi.tiangolo.com/
- https://docs.pydantic.dev/
- https://docs.pytest.org/en/6.2.x/fixture.html