from django.db import models


class Note(models.Model):
    CATEGORY_CHOICES = [
        ("general", "General"),
        ("work", "Work"),
        ("learning", "Learning"),
        ("personal", "Personal"),
    ]

    title = models.CharField(max_length=200)
    content = models.TextField(blank=True, default="")
    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES,
        default="general",
    )
    is_pinned = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-is_pinned", "-created_at"]

    def __str__(self):
        return self.title

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "content": self.content,
            "category": self.category,
            "is_pinned": self.is_pinned,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat(),
        }
