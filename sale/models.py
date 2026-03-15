from django.db import models

class Company(models.Model):
    title = models.CharField(unique=True)
    phone = models.CharField()
    addres = models.CharField()
    products_count = models.PositiveIntegerField()

    def __str__(self):
        return self.title

class Customer(models.Model):
    name = models.CharField()

    def __str__(self):
        return self.name

class Product(models.Model):
    title = models.CharField()
    quantity = models.PositiveIntegerField()
    price = models.PositiveIntegerField()
    company = models.ForeignKey(Company, on_delete=models.CASCADE)

    def __str__(self):
        return self.title

class Sale(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='customer')
    product = models.ForeignKey(Product, on_delete=models.DO_NOTHING, related_name='product')
    count = models.PositiveIntegerField()
    total = models.PositiveIntegerField()
    created_at = models.DateField(auto_now=True)

    def __str__(self):
        return f'{self.product} | {self.count} | {self.customer}'