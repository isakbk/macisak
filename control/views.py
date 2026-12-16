from rest_framework.views import APIView
from rest_framework.response import Response
from .models import AppControl


class StatusView(APIView):
    authentication_classes = []
    permission_classes = []

    def get(self, request):
        ctrl, _ = AppControl.objects.get_or_create(pk=1)
        resp = Response({"enabled": ctrl.enabled})
        resp["Cache-Control"] = "no-store"
        return resp