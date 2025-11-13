from django.db import models
from reservations.models import Reservation

class MenuItem(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.name} - {self.price}"


class PosOrder(models.Model):
    reservation = models.ForeignKey(Reservation, on_delete=models.CASCADE, related_name='pos_orders')
    table_number = models.CharField(max_length=10)
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order {self.id} - Table {self.table_number}"


class PosOrderItem(models.Model):
    pos_order = models.ForeignKey(PosOrder, on_delete=models.CASCADE, related_name='items')
    menu_item = models.ForeignKey(MenuItem, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.quantity} x {self.menu_item.name} (Order {self.pos_order.id})"

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        # Update order total whenever an item is added/updated
        order_total = sum(item.menu_item.price * item.quantity for item in self.pos_order.items.all())
        self.pos_order.total = order_total
        self.pos_order.save()
