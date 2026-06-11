from django.urls import reverse_lazy
from rest_framework.test import APITestCase
from listings.models import Band,Listing


class TestBAnd(APITestCase):
    url=reverse_lazy('band-list')

    f''' def format_datetime(self,value):
           return value.strftime("%y-%m-%dT%H:%M:%S.%fZ") '''
    
    def test_list(self):
        band=Band.objects.create(name='Nightfall',active=True,year_formed=2000)
        Band.objects.create(name="lion story",active=False,year_formed=2005)

        response= self.client.get(self.url)
        self.assertEqual(response.status_code,200)
        
        expected=[
            {
                  'pk':band.pk,
                  'name':band.name,
                  'gerne':band.gerne,
                  'biography':band.biography,
                  'year_formed':band.year_formed,
                  'active':band.active,
                  'official_homepage':band.official_homepage,
                 
            }
        ]

        self.assertEqual(expected,response.json())
     

