from rest_framework import serializers
from listings.models import Band ,Listing


class ListingSerialiazer(serializers.ModelSerializer):
    class Meta:
        model = Listing
        fields = ['pk', 'title', 'description', 'sold', 'year', 'type']


class BandListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Band
        fields = ['pk', 'name', 'gerne', 'biography', 'year_formed', 'active', 'official_homepage']
          
    def validate_name(self,value):
        if Band.objects.filter(name=value).exists():
           raise serializers.ValidationError('category already exists')
        
        return value
    def validate(self, data):
        if data['name'] not in data['biography']:
           raise serializers.ValidationError('name must be in biography')
        return data
    
class BandDetailSerializer(serializers.ModelSerializer):
    listings = serializers.SerializerMethodField()
    
    class Meta:
        model = Band
        fields = ['pk', 'name', 'gerne', 'biography', 'year_formed', 'active', 'official_homepage', 'listings']
    
    def get_listings(self, instance): 
        query_set = instance.listings.filter(sold=False)
        serializer = ListingSerialiazer(query_set, many=True)
        return serializer.data
  