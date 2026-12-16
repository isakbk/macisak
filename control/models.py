from django.db import models


class AppControl(models.Model):
    enabled = models.BooleanField(default=True, help_text="Tick = exe can run. Untick = exe closes in ~4 seconds.")
    updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return "ON" if self.enabled else "OFF"

    def save(self, *args, **kwargs):
        self.pk = 1  # only one row
        super().save(*args, **kwargs)

    class Meta:
        verbose_name = "App control"
        verbose_name_plural = "App control"