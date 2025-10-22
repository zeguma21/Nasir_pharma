from django.db import models
from customers.models import Customer

ORDER_STATUS = [
    ('pending', 'Pending'),
    ('confirmed', 'Confirmed'),
    ('cancelled', 'Cancelled'),
    ('completed', 'Completed'),
]

class Order(models.Model):
    customer = models.ForeignKey(
        Customer,
        on_delete=models.SET_NULL,   # Customer delete ho jaye to order ka customer NULL ho jaye
        null=True,                   # NULL allowed
        blank=True,                  # Form me empty allowed
        related_name='orders'
    )
    status = models.CharField(max_length=20, choices=ORDER_STATUS, default='pending')
    total_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    remaining_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    note = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        if self.customer:
            return f"ORD-{self.id} — {self.customer.name}"
        return f"ORD-{self.id} — Unknown Customer"
