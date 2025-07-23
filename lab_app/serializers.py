from rest_framework import serializers
from .models import (
    HomePageContent, bannerImage, labInfo, ResearchArea, Publication, Projects,
    Professor, Student, NewsandEvents, careerOpportunities,
    LabLocation, UniversityInfo, AboutLab
)

class HomePageContentSerializer(serializers.ModelSerializer):
    class Meta:
        model = HomePageContent
        fields = '__all__'

class BannerImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = bannerImage
        fields = '__all__'

class LabInfoSerializer(serializers.ModelSerializer):
    class Meta:
        model = labInfo
        fields = '__all__'

class ResearchAreaSerializer(serializers.ModelSerializer):
    class Meta:
        model = ResearchArea
        fields = '__all__'

class PublicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Publication
        fields = '__all__'

class ProjectsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Projects
        fields = '__all__'

class ProfessorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Professor
        fields = '__all__'

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'

class NewsAndEventsSerializer(serializers.ModelSerializer):
    class Meta:
        model = NewsandEvents
        fields = '__all__'

class CareerOpportunitiesSerializer(serializers.ModelSerializer):
    class Meta:
        model = careerOpportunities
        fields = '__all__'

class LabLocationSerializer(serializers.ModelSerializer):
    class Meta:
        model = LabLocation
        fields = '__all__'

class UniversityInfoSerializer(serializers.ModelSerializer):
    class Meta:
        model = UniversityInfo
        fields = '__all__'

class AboutLabSerializer(serializers.ModelSerializer):
    class Meta:
        model = AboutLab
        fields = '__all__'
