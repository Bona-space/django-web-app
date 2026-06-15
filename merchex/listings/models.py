from django.db import models,transaction
from django.core.validators import MaxValueValidator,MinValueValidator

# Create your models here.
class Band(models.Model):
    class Gerne(models.TextChoices):
        HIP_HOP="HH"
        SYNTH_POP="SP"
        ALTERNATIVE_ROCK="AR"
        KOMPA="K"
    name=models.fields.CharField(max_length=100)
    gerne=models.fields.CharField(choices=Gerne.choices,max_length=5)
    biography=models.fields.CharField(max_length=100)
    year_formed=models.fields.IntegerField(validators=[MinValueValidator(1900),
                                                       MaxValueValidator(2021)])
    active=models.fields.BooleanField(default=True)
    official_homepage=models.fields.URLField(null=True,blank=True)

    @transaction.atomic
    def __str__(self):
        return f"{self.name}"
    def disable(self):
        if self.active is False:
            return
        self.active=False
        self.save()
        self.listings.update(sold=True)

class Listing(models.Model):
    class Type(models.TextChoices):
        RECORDS="RECS"
        CLOTHINGS="CLO"
        POSTERS="POS"
        MICSELLANEOUS="MICS"

    title=models.fields.CharField(max_length=100)
    description=models.fields.CharField(max_length=100)
    sold=models.fields.BooleanField(default=False)
    year=models.fields.IntegerField(null=True,blank=True)
    type=models.fields.CharField(choices=Type.choices,max_length=7)
    band=models.ForeignKey(Band,null=True,on_delete=models.SET_NULL,related_name='listings')

    def __str__(self):
        return self.title
