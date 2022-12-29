# Fast API Starter Template

Fast API Routers are the equivalent of Flask Blueprints

Route responses can have customized Request and Response classes. These classes are enforced by pydantic and automatically populates the Swagger UI to explicitly define allowable JSON request and responses.

Fast API Setting is the equivalent of Flask Config.

## Environments

- [stg/uat](https://fastapi-starter-template-wjrnu3p4ya-uc.a.run.app/docs)
- [prod](https://fastapi-starter-template-5e6jpx6znq-uc.a.run.app)

## Getting Started

Set up your virtual environment with `virtualenv venv` and `source venv/bin/activate`.

Similar to Flask, pip install the requirements file and run the `start_local.sh`.

```
pip install -r requirements.txt
./start_local.sh
```

Visit http://localhost:8080 to verify the healthcheck.

Visit http://localhost:8080/docs or http://localhost:8080/redocs for the documentation page.

## Testing

Run pytests by running the command:
```
pytest
```

To include test code coverage from [pytest-cov], run the following from the root directory:
```
pytest --cov=src 
```

Example output may look like 
```
rootdir: /Users/JustinRWong/Desktop/Projects/neon/fastapi-starter-template
plugins: cov-4.0.0, anyio-3.6.2
collected 2 items                                                                                                                                                                                                                                                                            

src/test_app.py .                                                                                                                                                                                                                                                                      [ 50%]
src/routers/test_ytt_router.py .                                                                                                                                                                                                                                                       [100%]

---------- coverage: platform darwin, python 3.10.0-final-0 ----------
Name                                 Stmts   Miss  Cover
--------------------------------------------------------
src/app.py                              34      3    91%
src/feature_flags.py                     4      0   100%
src/metadata_tags.py                     1      0   100%
src/models/http_request_models.py        7      0   100%
src/models/http_response_models.py      28      0   100%
src/models/youtube_transcriber.py       12      2    83%
src/routers/router_utils.py              8      1    88%
src/routers/test_ytt_router.py          20      0   100%
src/routers/ytt_router.py               10      0   100%
src/settings.py                          6      0   100%
src/test_app.py                         23      5    78%
--------------------------------------------------------
TOTAL                                  153     11    93%
```

# References

- https://fastapi.tiangolo.com/
- https://docs.pydantic.dev/
- https://docs.pytest.org/en/6.2.x/fixture.html
- https://github.com/GoogleCloudPlatform/cloud-build-samples/blob/main/python-example-flask/cloudbuild.yaml
- https://testdriven.io/blog/fastapi-crud/