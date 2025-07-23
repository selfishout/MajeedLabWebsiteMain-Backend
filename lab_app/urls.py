from django.urls import path
from .views import *

urlpatterns = [
    path('home/', HomePageContentListCreateView.as_view()),
    path('home/<int:pk>/', HomePageContentDetailView.as_view()),

    path('banners/', BannerImageListCreateView.as_view()),
    path('banners/<int:pk>/', BannerImageDetailView.as_view()),

    path('labinfo/', LabInfoListCreateView.as_view()),
    path('labinfo/<int:pk>/', LabInfoDetailView.as_view()),

    path('research/', ResearchAreaListCreateView.as_view()),
    path('research/<int:pk>/', ResearchAreaDetailView.as_view()),

    path('publications/', PublicationListCreateView.as_view()),
    path('publications/<int:pk>/', PublicationDetailView.as_view()),

    path('projects/', ProjectsListCreateView.as_view()),
    path('projects/<int:pk>/', ProjectsDetailView.as_view()),

    path('professor/', ProfessorListCreateView.as_view()),
    path('professor/<int:pk>/', ProfessorDetailView.as_view()),

    path('students/', StudentListCreateView.as_view()),
    path('students/<int:pk>/', StudentDetailView.as_view()),

    path('news/', NewsAndEventsListCreateView.as_view()),
    path('news/<int:pk>/', NewsAndEventsDetailView.as_view()),

    path('careers/', CareerOpportunitiesListCreateView.as_view()),
    path('careers/<int:pk>/', CareerOpportunitiesDetailView.as_view()),

    path('locations/', LabLocationListCreateView.as_view()),
    path('locations/<int:pk>/', LabLocationDetailView.as_view()),

    path('university/', UniversityInfoListCreateView.as_view()),
    path('university/<int:pk>/', UniversityInfoDetailView.as_view()),

    path('about-lab/', AboutLabRetrieveUpdateView.as_view()),
]
