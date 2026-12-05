from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Livro
from .serializers import LivroSerializers

@api_view(['GET','POST'])
def livos_lista(request):
    if request.method == 'GET':
        livros = Livro.objects.all()
        serializer = LivroSerializers(livros,many=True)
        return Response(serializer.data)


    if request.method == 'POST':
        serializer = LivroSerializers(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET','PUT','PATCH','DELETE'])
def livro_detalhe(request, pk):
    try:
        livro = Livro.objects.get(pk=pk)
    except Livro.DoesNotExist:
        return Response({'detail': 'Livro não encontrado.'},status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = LivroSerializers(livro)
        return Response(serializer.data)

    if request.method in ['PUT', 'PATCH']:
        parcial = request.method == 'PATCH'
        serializer = LivroSerializers(Livro, data=request.data, partial=parcial)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_RESQUEST)

    if method == 'DELETE':
        livro.delete()
        livro = None
        return Response(status=status.HTTP_204_NO_CONTENT)