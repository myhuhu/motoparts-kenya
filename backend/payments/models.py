from django.db import models

from orders.models import Order


class Payment(models.Model):
    STATUS_CHOICES = [
        ("PENDING", "Pending"),
        ("SUCCESS", "Success"),
        ("FAILED", "Failed"),
        ("CANCELLED", "Cancelled"),
    ]

    order = models.ForeignKey(Order, related_name="payments", on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=20)
    amount = models.DecimalField(max_digits=12, decimal_places=2)

    merchant_request_id = models.CharField(max_length=100, blank=True)
    checkout_request_id = models.CharField(
    max_length=100,
    blank=True,
    unique=True,
    null=True,
    db_index=True
)                                       

    mpesa_receipt_number = models.CharField(max_length=50, blank=True)
    transaction_date = models.CharField(max_length=30, blank=True)
    # Amount Safaricom confirms was actually paid. Falls back to `amount` when
    # the callback/query carries no Amount field.
    amount_paid = models.DecimalField(
        max_digits=12, decimal_places=2, null=True, blank=True,
        help_text="Amount confirmed as paid by Safaricom",
    )

    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="PENDING")
    result_code = models.CharField(max_length=10, blank=True)
    result_description = models.TextField(blank=True)

    raw_callback = models.JSONField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

class MpesaConfig(models.Model):
    """Singleton-ish config for Daraja credentials, editable from Django admin."""

    ENV_CHOICES = [("sandbox", "Sandbox"), ("production", "Production")]

    consumer_key = models.CharField(max_length=200, blank=True)
    consumer_secret = models.CharField(max_length=200, blank=True)
    shortcode = models.CharField(max_length=20, default="174379")
    passkey = models.CharField(max_length=200, blank=True)
    callback_url = models.URLField(max_length=500, blank=True)
    environment = models.CharField(max_length=20, choices=ENV_CHOICES, default="sandbox")
    paybill = models.CharField(max_length=20, blank=True)
    till_number = models.CharField(max_length=20, blank=True)
    phone_number = models.CharField(max_length=20, blank=True, help_text="Receiving number")

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "M-Pesa config"
        verbose_name_plural = "M-Pesa config"

    def __str__(self):
        return f"MpesaConfig({self.environment}, {self.shortcode})"

    @classmethod
    def get(cls):
        obj = cls.objects.first()
        if obj is None:
            obj = cls.objects.create()
        return obj
