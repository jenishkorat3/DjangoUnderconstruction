from django.db import models


class UnderConstruction(models.Model):
    is_under_construction = models.BooleanField(default=False)
    note = models.CharField(blank=True, null=True, help_text="Note for under construction mode.")
    duration = models.DateTimeField(blank=True, null=True, help_text="End Date and Time for under construction mode.")
    update_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Under Construction: {self.is_under_construction}"
