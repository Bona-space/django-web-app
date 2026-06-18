from rest_framework.viewsets import ModelViewSet,ReadOnlyModelViewSet
from listings.models import Listing,Band
from listings.serializers import BandListSerializer,ListingSerialiazer,BandDetailSerializer
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated,IsAdminUser



# ===================== MXIN========================

class MultipleSerializerMixin:
    detail_serializer_class=None
    def get_serializer_class(self):
        if self.action=='retrieve' and self.detail_serializer_class is not None:
            return self.detail_serializer_class
        return super().get_serializer_class()
    

# =============== BAND VIEW =======================


class BandViewSet(ReadOnlyModelViewSet):
    serializer_class=BandListSerializer
    detail_serializer_class=BandDetailSerializer
    def get_queryset(self):
        return Band.objects.filter(active=True)
    
   
    
    @action(detail=True,methods=['POST'])
    def disable(self,request,pk):
        self.get_object().disable()
        return Response()
# =============== LISTING VIEV ======================

class ListingViewSet(ReadOnlyModelViewSet):

    permission_classes=[IsAuthenticated]
    serializer_class=ListingSerialiazer
    def get_queryset(self):
        queryset=Listing.objects.filter(sold=False)
        band_id=self.request.GET.get('band_id')
        if band_id is not None:
            queryset=queryset.filter(band_id=band_id)
        return queryset
        

# =================== ADMIN==============================

class AdminBandListViewSet(MultipleSerializerMixin,ModelViewSet):
    serializer_class=BandListSerializer
    detail_serializer_class=BandDetailSerializer
    permission_classes=[IsAuthenticated]
    def get_queryset(self):
        return Band.objects.all()