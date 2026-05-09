from rest_framework.response import Response


def ok(data=None, status=200):
    return Response({"data": data, "error": None}, status=status)


def err(message, status=400):
    return Response({"data": None, "error": message}, status=status)
