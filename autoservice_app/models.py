from django.db import models


# Create your models here.
class Client(models.Model):
    vardas = models.CharField(max_length=20)
    pavarde = models.CharField(max_length=20)
    el_pastas = models.EmailField(max_length=25)
    tel_nr = models.CharField(max_length=13)

    def __str__(self) -> str:
        return f"{self.pavarde} {self.vardas}"

class Car(models.Model):
    client = models.ForeignKey(Client, on_delete=models.SET_NULL, null=True)
    marke = models.CharField(max_length=100)
    modelis = models.CharField(max_length=100)
    metai = models.IntegerField()
    vin = models.CharField(max_length=26)
    valstybiniai = models.CharField(max_length=10)

    def __str__(self) -> str:
        return f"{self.marke} {self.modelis} {self.valstybiniai}"

class RepairOrder(models.Model):
    car = models.ForeignKey(Car, on_delete=models.SET_NULL, null=True)
    vardas = models.CharField(max_length=20)
    Data = models.DateField(null=True, blank=True)
    Gedimas = models.TextField(null=True, blank=True)
    STATUS_CHOICES = [
        ('p', 'Priimta'),
        ('v', 'vykdoma'),
        ('i', 'įvykdyta'),
        ('g', 'Galima atsiimti')
    ]
    statusas = models.CharField(max_length=1, choices=STATUS_CHOICES, default='p')

    def __str__(self) -> str:
        return f"{self.vardas}, {self.Gedimas}, {self.Data}, {self.statusas}"


class Service(models.Model):
    pavadinimas = models.CharField(max_length=200)
    kaina = models.FloatField()
    paslaugos_aprasymas = models.TextField(blank=True, null=True)

    def __str__(self) -> str:
        return f"{self.pavadinimas}, {self.kaina}, {self.paslaugos_aprasymas} Eur"

class OrderService(models.Model):
    remonto_uzsakymas = models.ForeignKey(RepairOrder, on_delete=models.SET_NULL, null=True)
    servisas = models.ForeignKey(Service, on_delete=models.SET_NULL, null=True)
    kiekis = models.FloatField(default=1)

    def __str__(self) -> str:
        return f"{self.remonto_uzsakymas} – {self.servisas} (x{self.kiekis})"

