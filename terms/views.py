from django.db.models import Q
from django.views.generic import DetailView, ListView
from rest_framework import permissions, viewsets

from .models import Category, Term
from .serializers import CategorySerializer, TermSerializer


class TermViewDetail(DetailView):
    """Detail page for one term."""

    model = Term

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["categories"] = Category.objects.filter().distinct()
        return context


class TermViewAlphabetList(ListView):
    """Terms whose long name starts with the letter in the URL."""

    model = Term
    template_name = "terms/term_list.html"
    paginate_by = 50

    def get_queryset(self):
        return self.model.objects.filter(
            long__istartswith=self.kwargs["alphabet"]
        ).distinct()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["alphabet"] = self.kwargs.get("alphabet", "a")
        return context


class TermViewList(ListView):
    """All terms, or those matching the ``q`` query parameter."""

    model = Term
    paginate_by = 50

    def get_queryset(self):
        query = self.request.GET.get("q")
        if query:
            return self.model.objects.filter(
                Q(short__icontains=query) | Q(long__icontains=query)
            ).distinct()
        return self.model.objects.all()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["categories"] = Category.objects.filter().distinct()
        return context


class CategoryViewDetail(DetailView):
    model = Category


class CategoryViewList(ListView):
    model = Category


class TermAPIViewSet(viewsets.ModelViewSet):
    """Terms API. Anyone can read; writes need the model's add/change/delete
    permission."""

    permission_classes = [permissions.DjangoModelPermissionsOrAnonReadOnly]
    queryset = Term.objects.all().order_by("-rank")
    serializer_class = TermSerializer


class CategoryAPIViewSet(viewsets.ModelViewSet):
    """Categories API, with the same permissions as the terms API."""

    permission_classes = [permissions.DjangoModelPermissionsOrAnonReadOnly]
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
