from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Item
from .serializers import ItemSerializer

class ItemViewSet(viewsets.ModelViewSet):
    queryset = Item.objects.filter(is_active=True)
    serializer_class = ItemSerializer

    filterset_fields = ["category"]
    search_fields = ["name", "category"]
    ordering_fields = ["final_price", "created_at"]

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.is_active = False
        instance.save()
        return Response({"message":f"item {instance.name} is deleted."},status=status.HTTP_204_NO_CONTENT)

    @action(detail=False, methods=['get'])
    def discounted(self, request):
        queryset = self.get_queryset().filter(discount__gt=0)
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)

