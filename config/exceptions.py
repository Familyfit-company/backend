import json

from rest_framework.views import exception_handler
from rest_framework.response import Response


def envelope_exception_handler(exc, context):
    response = exception_handler(exc, context)
    if response is None:
        return None
    payload = response.data
    if isinstance(payload, dict) and len(payload) == 1 and "detail" in payload:
        message = str(payload["detail"])
    else:
        message = json.dumps(payload) if isinstance(payload, (dict, list)) else str(payload)
    return Response({"data": None, "error": message}, status=response.status_code)
