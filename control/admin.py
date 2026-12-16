from django.contrib import admin
from .models import AppControl


@admin.register(AppControl)
class AppControlAdmin(admin.ModelAdmin):
    list_display = ("__str__", "enabled", "updated")
    list_editable = ("enabled",)

    def has_add_permission(self, request):
        return not AppControl.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False