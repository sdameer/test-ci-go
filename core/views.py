from rest_framework.views import APIView , Response
from rest_framework import status

class HELLO(APIView):
    def get(self, request):
        return Response(
            {
                "message" : "working ..."                
            },
            status=status.HTTP_200_OK    
        )
        
        
class HI(APIView):
    def get(self, request):
        return Response(status=status.HTTP_200_OK)        
    
    