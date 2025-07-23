from rest_framework import generics
from .models import (
    HomePageContent, bannerImage, labInfo, ResearchArea, Publication, Projects,
    Professor, Student, NewsandEvents, careerOpportunities,
    LabLocation, UniversityInfo, AboutLab
)
from .serializers import (
    HomePageContentSerializer, BannerImageSerializer, LabInfoSerializer, ResearchAreaSerializer,
    PublicationSerializer, ProjectsSerializer, ProfessorSerializer, StudentSerializer, NewsAndEventsSerializer,
    CareerOpportunitiesSerializer, LabLocationSerializer, UniversityInfoSerializer, AboutLabSerializer
)

import os



# HomePageContent
class HomePageContentListCreateView(generics.ListCreateAPIView):
    queryset = HomePageContent.objects.all()
    serializer_class = HomePageContentSerializer

class HomePageContentDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = HomePageContent.objects.all()
    serializer_class = HomePageContentSerializer


# BannerImage
class BannerImageListCreateView(generics.ListCreateAPIView):
    queryset = bannerImage.objects.all()
    serializer_class = BannerImageSerializer

class BannerImageDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = bannerImage.objects.all()
    serializer_class = BannerImageSerializer


# LabInfo
class LabInfoListCreateView(generics.ListCreateAPIView):
    queryset = labInfo.objects.all()
    serializer_class = LabInfoSerializer

class LabInfoDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = labInfo.objects.all()
    serializer_class = LabInfoSerializer


# ResearchArea
class ResearchAreaListCreateView(generics.ListCreateAPIView):
    queryset = ResearchArea.objects.all()
    serializer_class = ResearchAreaSerializer

class ResearchAreaDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = ResearchArea.objects.all()
    serializer_class = ResearchAreaSerializer


# Publication
class PublicationListCreateView(generics.ListCreateAPIView):
    queryset = Publication.objects.all()
    serializer_class = PublicationSerializer

class PublicationDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Publication.objects.all()
    serializer_class = PublicationSerializer

    def patch(self, request, *args, **kwargs):
        kwargs['partial'] = True
        return self.update(request, *args, **kwargs)

# Projects
class ProjectsListCreateView(generics.ListCreateAPIView):
    queryset = Projects.objects.all()
    serializer_class = PublicationSerializer

class ProjectsDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Projects.objects.all()
    serializer_class = ProjectsSerializer


# Professor
class ProfessorListCreateView(generics.ListCreateAPIView):
    queryset = Professor.objects.all()
    serializer_class = ProfessorSerializer

class ProfessorDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Professor.objects.all()
    serializer_class = ProfessorSerializer

    def perform_update(self, serializer):
        instance = self.get_object()
        old_picture = instance.image.path if instance.image else None  # Adjust field name if needed

        updated_instance = serializer.save()

        # Delete old picture if it's changed
        new_picture = updated_instance.image.path if updated_instance.image else None
        if old_picture and old_picture != new_picture and os.path.exists(old_picture):
            os.remove(old_picture)


# Student
class StudentListCreateView(generics.ListCreateAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

class StudentDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

    def patch(self, request, *args, **kwargs):
        kwargs['partial'] = True
        return self.update(request, *args, **kwargs)


# NewsandEvents
class NewsAndEventsListCreateView(generics.ListCreateAPIView):
    queryset = NewsandEvents.objects.all()
    serializer_class = NewsAndEventsSerializer

class NewsAndEventsDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = NewsandEvents.objects.all()
    serializer_class = NewsAndEventsSerializer


# CareerOpportunities
class CareerOpportunitiesListCreateView(generics.ListCreateAPIView):
    queryset = careerOpportunities.objects.all()
    serializer_class = CareerOpportunitiesSerializer

class CareerOpportunitiesDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = careerOpportunities.objects.all()
    serializer_class = CareerOpportunitiesSerializer


# LabLocation
class LabLocationListCreateView(generics.ListCreateAPIView):
    queryset = LabLocation.objects.all()
    serializer_class = LabLocationSerializer

class LabLocationDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = LabLocation.objects.all()
    serializer_class = LabLocationSerializer


# UniversityInfo
class UniversityInfoListCreateView(generics.ListCreateAPIView):
    queryset = UniversityInfo.objects.all()
    serializer_class = UniversityInfoSerializer

class UniversityInfoDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = UniversityInfo.objects.all()
    serializer_class = UniversityInfoSerializer


# About Lab
from rest_framework.permissions import IsAdminUser

class AboutLabRetrieveUpdateView(generics.RetrieveUpdateAPIView):
    queryset = AboutLab.objects.all()
    serializer_class = AboutLabSerializer
    permission_classes = [IsAdminUser]

    def get_object(self):
        # Always return the first (and only) AboutLab instance
        obj, created = AboutLab.objects.get_or_create(pk=1)
        return obj
