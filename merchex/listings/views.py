from rest_framework.viewsets import ModelViewSet,ReadOnlyModelViewSet
from rest_framework.response import Response
from listings.models import Listing,Band
from listings.serializers import BandSerializer,ListingSerialiazer

# =============== BAND VIEW =======================

class BandViewSet(ReadOnlyModelViewSet):
    serializer_class=BandSerializer
    def get_queryset(self):
        return Band.objects.filter(active=True)
    
  
# =============== LISTING VIEV ======================

class ListingViewSet(ReadOnlyModelViewSet):
    serializer_class=ListingSerialiazer
    def get_queryset(self):
        queryset=Listing.objects.filter(sold=False)
        band_id=self.request.GET.get('band_id')
        if band_id is not None:
            queryset=queryset.filter(band_id=band_id)
        return queryset
        

