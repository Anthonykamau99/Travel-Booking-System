from django.db import models

class Destination(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='destinations/', blank=True, null=True)

    def __str__(self):
        return self.name



class Booking(models.Model):
    customer_name = models.CharField(max_length=100)
    customer_email = models.EmailField()
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE)
    booking_date = models.DateField(auto_now_add=True)
    travel_date = models.DateField()

    def __str__(self):
        return f"{self.customer_name} - {self.destination.name}"

class Booking(models.Model):
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    booking_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.destination.name}"
