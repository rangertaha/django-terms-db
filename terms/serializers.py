from rest_framework import serializers

from .models import Category, Term


class TermSerializer(serializers.HyperlinkedModelSerializer):
    categories = serializers.StringRelatedField(many=True)

    class Meta:
        model = Term
        fields = (
            "rank",
            "categories",
            "short",
            "long",
            "description",
            "created",
            "updated",
        )


class CategorySerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Category
        fields = ("slug", "name", "count")
