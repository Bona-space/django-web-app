from rest_framework.serializers import ModelSerializer
from listings.models import Band ,Listing


class BandSerializer(ModelSerializer):
    class Meta:
        model=Band
        fields=['pk','name','gerne','biography','year_formed','active','official_homepage']

class ListingSerialiazer(ModelSerializer):
    class Meta:
        model=Listing
        fields=['pk','title','description','sold','year','type','band']