from django.db import models

# Create your models here.
class Item(models.Model):
    name = models.CharField(max_length=50)
    category = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    discount = models.DecimalField(max_digits=5, decimal_places=2, default=0)  # percentage (0–100)
    final_price = models.DecimalField(max_digits=10, decimal_places=2, editable=False)
    created_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    def save(self,*args, **kwargs):
        if self.discount > 0:
            self.final_price = self.price - (self.price * (self.discount/100))
        else:
            self.final_price = self.price
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name
        
