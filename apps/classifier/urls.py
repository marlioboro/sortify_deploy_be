from django.urls import path
from .views import ClassifyView, CategoriesView

urlpatterns = [
    path("", ClassifyView.as_view(), name="classify"),
    path("categories/", CategoriesView.as_view(), name="classify-categories"),  # ← tambah ini
]
