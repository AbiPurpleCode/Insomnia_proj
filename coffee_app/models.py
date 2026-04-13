from django.db import models

class Order(models.Model):
    customer_name = models.CharField(max_length=100)
    coffee_type = models.CharField(max_length=100)
    quantity = models.IntegerField()
    branch = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

     # 🔥 ADD THIS PART (new)
    status = models.CharField(
        max_length=20,
        choices=[
            ('Pending', 'Pending'),
            ('Completed', 'Completed'),
            ('Cancelled', 'Cancelled')
        ],
        default='Pending'
    )

    def __str__(self):
        return self.customer_name