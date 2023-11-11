from typing import List, Union

from pydantic import BaseModel, ConfigDict


class Whoami(BaseModel):
    """
    Represents the Whoami model, which includes the output of calling curlmyip.org.
    """
    # source ip of client.
    ip: str
    # ip address bounces for client ip address to reach server.
    acess_route: List[str]
    # headers from the request.
    headers: dict = {}
    # content returned by curlmyip, which should be the server's ip address.
    curlmyip_response_content: Union[object, bytes]
    # headesr in the request to curlmyip from the server.
    curlmyip_response_headers: dict

    model_config = ConfigDict(json_schema_extra={
        "example": {
            "curlmyip_response_content": "b'104.155.146.30\\n'",
        }
    })
