from rest_framework import serializers

from .models import Category, Term


class TermSerializer(serializers.HyperlinkedModelSerializer):
    """Term fields, with categories as their names."""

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
    """Category slug, name and count."""

    class Meta:
        model = Category
        fields = ("slug", "name", "count")
