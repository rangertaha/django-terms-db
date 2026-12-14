from django.forms import ModelForm

from .models import Term


class TermForm(ModelForm):
    """Form for a term's categories, names and description."""

    class Meta:
        model = Term
        fields = ["categories", "short", "long", "description"]
