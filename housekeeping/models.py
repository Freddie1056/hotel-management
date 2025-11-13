from django.db import models
from rooms.models import Room
from staff.models import Staff  # Now this works

class Housekeeping(models.Model):
    TASK_STATUS = (
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('done', 'Done'),
    )

    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='housekeeping_tasks')
    staff = models.ForeignKey(Staff, on_delete=models.SET_NULL, null=True, blank=True, related_name='tasks')
    task_date = models.DateField()
    status = models.CharField(max_length=20, choices=TASK_STATUS, default='pending')
    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        staff_name = self.staff.name if self.staff else "Unassigned"
        return f"Task {self.id} - Room {self.room.room_number} ({staff_name})"
