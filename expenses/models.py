from django.db import models

CATEGORY_CHOICES = [
    ('food', 'Food and Drinks'),
    ('transport', 'Transport'),
    ('shopping', 'Shopping'),
    ('health', 'Health and Fitness'),
    ('entertainment', 'Entertainment'),
    ('bills', 'Bills and Utilities'),
    ('education', 'Education'),
    ('other', 'Other'),
]


class Expense(models.Model):

    title = models.CharField(max_length=200)

    amount = models.DecimalField(max_digits=10, decimal_places=2)

    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES,
        default='other'
    )

    date = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-date']

    def __str__(self):
        return self.title
