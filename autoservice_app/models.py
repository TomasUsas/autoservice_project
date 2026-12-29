from django.db import models


# Create your models here.
class Client(models.Model):
    vardas = models.CharField(max_length=20)
    pavarde = models.CharField(max_length=20)
    el_pastas = models.EmailField(max_length=50)
    tel_nr = models.CharField(max_length=13)

    class Meta:
        verbose_name = "Klientų duomenys"
        verbose_name_plural = "Klientai"

    def __str__(self) -> str:
        return f"{self.pavarde} {self.vardas}"

class Car(models.Model):
    client = models.ForeignKey(Client, on_delete=models.SET_NULL, null=True)
    marke = models.CharField(max_length=100)
    modelis = models.CharField(max_length=100)
    metai = models.IntegerField()
    vin = models.CharField(max_length=17)
    valstybiniai = models.CharField(max_length=10)

    class Meta:
        verbose_name = "Automobiliai"
        verbose_name_plural = "Automobilių informacija"

    def __str__(self) -> str:
        return f"{self.marke} {self.modelis} {self.valstybiniai}"

class RepairOrder(models.Model):
    car = models.ForeignKey(Car, on_delete=models.SET_NULL, null=True)
    data = models.DateField(null=True, blank=True)
    gedimas = models.TextField(null=True, blank=True)
    STATUS_CHOICES = [
        ('p', 'Priimta'),
        ('v', 'vykdoma'),
        ('i', 'įvykdyta'),
        ('g', 'Galima atsiimti')
    ]
    statusas = models.CharField(max_length=1, choices=STATUS_CHOICES, default='p')

    class Meta:
        verbose_name = "užsakymai"
        verbose_name_plural = "užsakymų istorija"

    def __str__(self) -> str:
        return f"{self.gedimas}, {self.data}, {self.statusas}"

    def total(self):
        res= sum(eilute.line_sum() for eilute in self.orderservice_set.all())
        return str(res)


class Service(models.Model):
    pavadinimas = models.CharField(max_length=200)
    kaina = models.FloatField()
    paslaugos_aprasymas = models.TextField(blank=True, null=True)
    darbo_valandos = models.FloatField(default=1.0, verbose_name="darbo_valandos")


    class Meta:
        verbose_name = "Atliekami darbai"
        verbose_name_plural = "Paslaugų sąrašas"

    def __str__(self) -> str:
        return f"{self.pavadinimas}, {self.kaina} {self.paslaugos_aprasymas} Eur"

class OrderService(models.Model):
    remonto_uzsakymas = models.ForeignKey(RepairOrder, on_delete=models.SET_NULL, null=True)
    servisas = models.ForeignKey(Service, on_delete=models.SET_NULL, null=True)
    kiekis = models.FloatField(default=1)

    def line_sum(self):
        return self.kiekis * self.servisas.kaina

    class Meta:
        verbose_name = "Užsakymų eilutės"
        verbose_name_plural = "Užsakymų eilutės"

    def __str__(self) -> str:
        return f"{self.remonto_uzsakymas}, {self.servisas}, paslaugos kiekis: {self.kiekis}"




