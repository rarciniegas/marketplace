from django.db import models
from django.conf import settings  # this points to your custom user model


class Item(models.Model):
    # Auto-incrementing primary key
    itemID = models.AutoField(primary_key=True)

    date_time = models.DateTimeField(auto_now_add=True)
    item_name = models.CharField(max_length=250)
    description = models.TextField(max_length=1000)

    start_bid = models.DecimalField(max_digits=12, decimal_places=2)
    reserve = models.DecimalField(max_digits=12, decimal_places=2)
    ends_in = models.DateTimeField()
    get_it_now = models.DecimalField(max_digits=12, decimal_places=2)

    returnable = models.BooleanField(default=False)

    CATEGORY_CHOICES = [
        ('Art', 'Art'),
        ('Books', 'Books'),
        ('Electronics', 'Electronics'),
        ('Home & Garden', 'Home & Garden'),
        ('Sporting Goods', 'Sporting Goods'),
        ('Toys', 'Toys'),
        ('Other', 'Other'),
    ]
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)

    # Proper relation to custom user model
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,   # points to accounts.CustomUser
        on_delete=models.CASCADE,
        related_name="items"
    )

    item_condition = models.IntegerField()

    created_at = models.DateTimeField(auto_now_add=True)

    # Photo field for the item
    photo = models.ImageField(upload_to="item_photos/", blank=True, null=True)

    def __str__(self):
        return f"{self.item_name} (by {self.user.username})"
