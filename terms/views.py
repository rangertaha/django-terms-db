from django.views.generic import DetailView, ListView
from rest_framework import viewsets

from .models import Category, Term
from .serializers import CategorySerializer, TermSerializer


class TermViewDetail(DetailView):
    model = Term

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["categories"] = Category.objects.filter().distinct()
        return context


class TermViewAlphabetList(ListView):
    model = Term
    template_name = "terms/term_list.html"
    paginate_by = 50

    def get_queryset(self):
        if self.kwargs["alphabet"]:
            return self.model.objects.filter(
                long__startswith=self.kwargs["alphabet"]
            ).distinct()
        else:
            return self.model.objects.filter(long__icontains="a").distinct()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["alphabet"] = self.kwargs.get("alphabet", "a")
        return context


class TermViewList(ListView):
    model = Term
    paginate_by = 50

    def get_queryset(self):
        if self.request.GET.get("q"):
            return self.model.objects.filter(
                long__icontains=self.request.GET["q"]
            ).distinct()
        else:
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
    """
    API endpoint that allows users to be viewed or edited.
    """

    queryset = Term.objects.all().order_by("-rank")
    serializer_class = TermSerializer


class CategoryAPIViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows users to b
    """

    queryset = Category.objects.all()
    serializer_class = CategorySerializer
