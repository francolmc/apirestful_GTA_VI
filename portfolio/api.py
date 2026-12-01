from rest_framework import filters, viewsets, generics, permissions
from .models import Categoria, Tecnologia, Proyecto
from .serializers import CategoriaSerializer, TecnologiaSerializer, RegistroSerializer, UsuarioSerializer, ProyectoSerializer
from .pagination import PaginacionEstandar

class CategoriaViewSet(viewsets.ModelViewSet):
    filter_backends = [
        filters.SearchFilter,
        filters.OrderingFilter
    ]
    search_fields = ['nombre']
    ordering_fields = ['nombre', 'id']
    ordering = ['nombre']
    pagination_class = PaginacionEstandar
    queryset = Categoria.objects.order_by('nombre')
    serializer_class = CategoriaSerializer

class TecnologiaViewSet(viewsets.ModelViewSet):
    queryset = Tecnologia.objects.order_by('nombre')
    serializer_class = TecnologiaSerializer

class RegistroView(generics.CreateAPIView):
    serializer_class = RegistroSerializer
    permission_classes = [permissions.AllowAny]

class PerfilView(generics.RetrieveAPIView):
    serializer_class = UsuarioSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user

class ProtectoViewSet(viewsets.ModelViewSet):
    filter_backends = [
        filters.SearchFilter,
        filters.OrderingFilter
    ]
    search_fields = ['titulo', 'descripcion']
    ordering_fields = ['titulo', 'id']
    ordering = ['titulo']
    pagination_class = PaginacionEstandar
    # queryset = Proyecto.objects.all()
    serializer_class = ProyectoSerializer

    def get_queryset(self):
        queryset = Proyecto.objects.select_related('categoria').prefetch_related('tecnologias')

        categoria = self.request.query_params.get('categoria')
        if categoria and categoria.isdigit():
            queryset = queryset.filter(categoria_id=categoria)

        ids = [int(x) for x in self.request.query_params.getlist('tecnologia') if x.isdigit()]
        for tecnologia_id in ids:
            queryset = queryset.filter(tecnologias=tecnologia_id)

        return queryset