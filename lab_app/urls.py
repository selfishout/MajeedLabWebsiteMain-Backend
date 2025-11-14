from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *
from .views import NewsViewSet, EventViewSet, RequestLoginCodeView, VerifyLoginCodeView
from .views import upload_image, serve_image

router = DefaultRouter()
router.register(r'news', NewsViewSet, basename='news')
router.register(r'events', EventViewSet, basename='events')
router.register(r'labimages', LabImageViewSet, basename='labimage')
router.register(r'labfiles', LabFileViewSet, basename='labfile')

urlpatterns = [
    path('', include(router.urls)),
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
    # path('news/', NewsAndEventsListCreateView.as_view()),  # REMOVE old news path
    # path('news/<int:pk>/', NewsAndEventsDetailView.as_view()),
    path('careers/', CareerOpportunitiesListCreateView.as_view()),
    path('careers/<int:pk>/', CareerOpportunitiesDetailView.as_view()),
    path('locations/', LabLocationListCreateView.as_view()),
    path('locations/<int:pk>/', LabLocationDetailView.as_view()),
    path('university/', UniversityInfoListCreateView.as_view()),
    path('university/<int:pk>/', UniversityInfoDetailView.as_view()),
    path('about-lab/', AboutLabRetrieveUpdateView.as_view()),
]

urlpatterns += [
    path('auth/request-code/', RequestLoginCodeView.as_view(), name='request-login-code'),
    path('auth/verify-code/', VerifyLoginCodeView.as_view(), name='verify-login-code'),
    path('labimage/upload/', upload_image, name='upload_image'),
    path('labimage/<int:image_id>/', serve_image, name='serve_image'),
    path('profile-image/upload/', upload_profile_image, name='upload_profile_image'),
    path('profile-cv/upload/', upload_profile_cv, name='upload_profile_cv'),
    path('labfile/<int:file_id>/', serve_file, name='serve_file'),
]
