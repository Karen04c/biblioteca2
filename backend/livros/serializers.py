from rest_framework import serializers
from .models import Livro

class LivroSerializers(serializers.ModelSerializer):
    class Meta:
        model = Livro
        fields = ['id','titulo','autor','genero','ano_publicacao']

    def validate_ano_publicacao(self,valor):
        if valor < 1450 or valor > 2026:
            raise serializers.ValidationError('Ano de publicação inválido')
        return valor