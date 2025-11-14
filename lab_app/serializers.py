from rest_framework import serializers
from .models import (
    HomePageContent, bannerImage, labInfo, ResearchArea, Publication, Projects,
    Professor, Student, NewsandEvents, careerOpportunities,
    LabLocation, UniversityInfo, AboutLab,
    AboutSection, AboutSectionImage, AboutSubSection, AboutSubSectionImage,
    News, Event, LoginCode, LabImage, LabFile
)
from django.contrib.auth import get_user_model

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

class LabImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = LabImage
        fields = ['id', 'name', 'content_type']

class LabFileSerializer(serializers.ModelSerializer):
    class Meta:
        model = LabFile
        fields = ['id', 'name', 'content_type']

class ProfessorSerializer(serializers.ModelSerializer):
    image_lab = LabImageSerializer(read_only=True)
    image_lab_id = serializers.PrimaryKeyRelatedField(queryset=LabImage.objects.all(), source='image_lab', write_only=True, required=False)
    class Meta:
        model = Professor
        fields = '__all__'

class StudentSerializer(serializers.ModelSerializer):
    image_lab = LabImageSerializer(read_only=True)
    image_lab_id = serializers.PrimaryKeyRelatedField(queryset=LabImage.objects.all(), source='image_lab', write_only=True, required=False)
    cv_lab = LabFileSerializer(read_only=True)
    cv_lab_id = serializers.PrimaryKeyRelatedField(queryset=LabFile.objects.all(), source='cv_lab', write_only=True, required=False)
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

class AboutSubSectionImageSerializer(serializers.ModelSerializer):
    image_lab = LabImageSerializer(read_only=True)
    image_lab_id = serializers.PrimaryKeyRelatedField(queryset=LabImage.objects.all(), source='image_lab', write_only=True, required=False)
    class Meta:
        model = AboutSubSectionImage
        fields = ['id', 'image_lab', 'image_lab_id']

class AboutSubSectionSerializer(serializers.ModelSerializer):
    images = AboutSubSectionImageSerializer(many=True, required=False)

    class Meta:
        model = AboutSubSection
        fields = ['id', 'title', 'description', 'order', 'images']

class AboutSectionImageSerializer(serializers.ModelSerializer):
    image_lab = LabImageSerializer(read_only=True)
    image_lab_id = serializers.PrimaryKeyRelatedField(queryset=LabImage.objects.all(), source='image_lab', write_only=True, required=False)
    class Meta:
        model = AboutSectionImage
        fields = ['id', 'image_lab', 'image_lab_id']

class AboutSectionSerializer(serializers.ModelSerializer):
    images = AboutSectionImageSerializer(many=True, required=False)
    subsections = AboutSubSectionSerializer(many=True, required=False)

    class Meta:
        model = AboutSection
        fields = ['id', 'title', 'description', 'order', 'images', 'subsections']

class AboutLabSerializer(serializers.ModelSerializer):
    sections = AboutSectionSerializer(many=True, required=False)

    class Meta:
        model = AboutLab
        fields = '__all__'

class NewsSerializer(serializers.ModelSerializer):
    class Meta:
        model = News
        fields = '__all__'

class EventSerializer(serializers.ModelSerializer):
    class Meta:
        model = Event
        fields = '__all__'

class LoginCodeRequestSerializer(serializers.Serializer):
    email = serializers.EmailField()

class LoginCodeVerifySerializer(serializers.Serializer):
    email = serializers.EmailField()
    code = serializers.CharField(max_length=8)
