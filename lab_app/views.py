from rest_framework import generics
from .models import (
    HomePageContent, bannerImage, labInfo, ResearchArea, Publication, Projects,
    Professor, Student, NewsandEvents, careerOpportunities,
    LabLocation, UniversityInfo, AboutLab, AboutSection, AboutSectionImage, AboutSubSection, AboutSubSectionImage, News, Event, LoginCode
)
from .serializers import (
    HomePageContentSerializer, BannerImageSerializer, LabInfoSerializer, ResearchAreaSerializer,
    PublicationSerializer, ProjectsSerializer, ProfessorSerializer, StudentSerializer, NewsAndEventsSerializer,
    CareerOpportunitiesSerializer, LabLocationSerializer, UniversityInfoSerializer, AboutLabSerializer, NewsSerializer, EventSerializer, LoginCodeRequestSerializer, LoginCodeVerifySerializer
)

import os
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
import json
from rest_framework import viewsets
from django.contrib.auth import get_user_model
from django.utils import timezone
from django.core.mail import send_mail
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
import random
from rest_framework.authtoken.models import Token

from django.http import HttpResponse, Http404
from .models import LabImage
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import render, redirect
from .serializers import LabImageSerializer
from rest_framework import mixins, viewsets
from rest_framework.decorators import api_view, parser_classes
from rest_framework.parsers import MultiPartParser, FormParser
from .models import LabFile
from .serializers import LabFileSerializer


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
        instance = serializer.save()
        
        # Handle image deletion
        if 'image' in serializer.validated_data:
            if serializer.validated_data['image'] == '':
                # Clear the image field
                if instance.image:
                    # Delete the file from storage
                    if os.path.exists(instance.image.path):
                        os.remove(instance.image.path)
                instance.image = None
                instance.save(update_fields=['image'])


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

    def perform_update(self, serializer):
        instance = serializer.save()
        
        # Handle file deletion by checking request.data directly
        # since empty strings might not be in validated_data
        request_data = serializer.context['request'].data
        
        # Handle image deletion
        if 'image' in request_data and request_data['image'] == '':
            # Clear the image field
            if instance.image:
                # Delete the file from storage
                if os.path.exists(instance.image.path):
                    os.remove(instance.image.path)
            instance.image = None
            instance.save(update_fields=['image'])
        
        # Handle cv deletion
        if 'cv' in request_data and request_data['cv'] == '':
            # Clear the cv field
            if instance.cv:
                # Delete the file from storage
                if os.path.exists(instance.cv.path):
                    os.remove(instance.cv.path)
            instance.cv = None
            instance.save(update_fields=['cv'])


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
    permission_classes = [AllowAny]  # Temporarily allow all for development

    def get_object(self):
        # Always return the first (and only) AboutLab instance
        obj, created = AboutLab.objects.get_or_create(pk=1)
        return obj

    def update(self, request, *args, **kwargs):
        instance = self.get_object()
        data = request.data
        sections_data = data.get('sections', [])
        if isinstance(sections_data, str):
            try:
                sections_data = json.loads(sections_data)
            except Exception:
                sections_data = []
        # --- Handle deleted images ---
        deleted_section_image_ids = data.get('deletedSectionImageIds', '[]')
        deleted_subsection_image_ids = data.get('deletedSubSectionImageIds', '[]')
        try:
            deleted_section_image_ids = json.loads(deleted_section_image_ids)
        except Exception:
            deleted_section_image_ids = []
        try:
            deleted_subsection_image_ids = json.loads(deleted_subsection_image_ids)
        except Exception:
            deleted_subsection_image_ids = []
        from .models import AboutSectionImage, AboutSubSectionImage
        import os
        # Delete section images
        for img_id in deleted_section_image_ids:
            try:
                img_obj = AboutSectionImage.objects.get(id=img_id)
                # No file deletion needed; just delete the DB record
                img_obj.delete()
            except AboutSectionImage.DoesNotExist:
                pass
        # Delete sub-section images
        for img_id in deleted_subsection_image_ids:
            try:
                img_obj = AboutSubSectionImage.objects.get(id=img_id)
                # No file deletion needed; just delete the DB record
                img_obj.delete()
            except AboutSubSectionImage.DoesNotExist:
                pass
        serializer = self.get_serializer(instance, data=data, partial=True)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)

        # --- Preserve and update sections/subsections/images by id ---
        existing_sections = {str(s.id): s for s in instance.sections.all()}
        sent_section_ids = set()
        for section in sections_data:
            section_id = str(section.get('id')) if section.get('id') else None
            images_data = section.pop('images', [])
            subsections_data = section.pop('subsections', [])
            if section_id and section_id in existing_sections:
                sec_obj = existing_sections[section_id]
                for attr, val in section.items():
                    setattr(sec_obj, attr, val)
                sec_obj.save()
                sent_section_ids.add(section_id)
            else:
                sec_obj = AboutSection.objects.create(about_lab=instance, **section)
                sent_section_ids.add(str(sec_obj.id))
            # Images: only add new images, keep existing
            for img in images_data:
                if not img.get('id'):
                    # If image_lab_id is provided, associate it
                    if img.get('image_lab_id'):
                        from .models import LabImage
                        try:
                            lab_img = LabImage.objects.get(id=img['image_lab_id'])
                            AboutSectionImage.objects.create(section=sec_obj, image_lab=lab_img)
                        except LabImage.DoesNotExist:
                            pass
                    elif img.get('upload_key') and img.get('upload_key') in request.FILES:
                        # Optionally, support direct upload fallback
                        from .models import LabImage
                        file = request.FILES[img['upload_key']]
                        lab_img = LabImage.objects.create(name=file.name, image_data=file.read(), content_type=file.content_type)
                        AboutSectionImage.objects.create(section=sec_obj, image_lab=lab_img)
            # Subsections
            existing_subs = {str(s.id): s for s in sec_obj.subsections.all()}
            sent_sub_ids = set()
            for sub in subsections_data:
                sub_id = str(sub.get('id')) if sub.get('id') else None
                sub_images_data = sub.pop('images', [])
                if sub_id and sub_id in existing_subs:
                    sub_obj = existing_subs[sub_id]
                    for attr, val in sub.items():
                        setattr(sub_obj, attr, val)
                    sub_obj.save()
                    sent_sub_ids.add(sub_id)
                else:
                    sub_obj = AboutSubSection.objects.create(section=sec_obj, **sub)
                    sent_sub_ids.add(str(sub_obj.id))
                # Subsection images: only add new images, keep existing
                for sub_img in sub_images_data:
                    if not sub_img.get('id'):
                        if sub_img.get('image_lab_id'):
                            from .models import LabImage
                            try:
                                lab_img = LabImage.objects.get(id=sub_img['image_lab_id'])
                                AboutSubSectionImage.objects.create(subsection=sub_obj, image_lab=lab_img)
                            except LabImage.DoesNotExist:
                                pass
                        elif sub_img.get('upload_key') and sub_img.get('upload_key') in request.FILES:
                            from .models import LabImage
                            file = request.FILES[sub_img['upload_key']]
                            lab_img = LabImage.objects.create(name=file.name, image_data=file.read(), content_type=file.content_type)
                            AboutSubSectionImage.objects.create(subsection=sub_obj, image_lab=lab_img)
            # Delete removed subsections
            for sub_id, sub_obj in existing_subs.items():
                if sub_id not in sent_sub_ids:
                    sub_obj.delete()
        # Delete removed sections
        for sec_id, sec_obj in existing_sections.items():
            if sec_id not in sent_section_ids:
                sec_obj.delete()
        return Response(self.get_serializer(instance).data)


class NewsViewSet(viewsets.ModelViewSet):
    queryset = News.objects.all().order_by('-date')
    serializer_class = NewsSerializer

    def perform_update(self, serializer):
        instance = serializer.save()
        
        # Handle image deletion
        if 'image' in serializer.validated_data:
            if serializer.validated_data['image'] == '':
                # Clear the image field
                if instance.image:
                    # Delete the file from storage
                    if os.path.exists(instance.image.path):
                        os.remove(instance.image.path)
                instance.image = None
                instance.save(update_fields=['image'])

class EventViewSet(viewsets.ModelViewSet):
    queryset = Event.objects.all().order_by('-date')
    serializer_class = EventSerializer

    def perform_update(self, serializer):
        instance = serializer.save()
        
        # Handle image deletion
        if 'image' in serializer.validated_data:
            if serializer.validated_data['image'] == '':
                # Clear the image field
                if instance.image:
                    # Delete the file from storage
                    if os.path.exists(instance.image.path):
                        os.remove(instance.image.path)
                instance.image = None
                instance.save(update_fields=['image'])

class RequestLoginCodeView(APIView):
    def post(self, request):
        serializer = LoginCodeRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        email = serializer.validated_data['email'].lower()
        # Remove domain restriction, just check user exists
        User = get_user_model()
        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            return Response({'detail': 'No user found with this email address.'}, status=404)
        code = f"{random.randint(10000000, 99999999)}"
        LoginCode.objects.create(user=user, code=code)
        subject = 'Your Majeed Lab Login Code'
        text_message = f'Your login code is: {code}'
        html_message = f'''
        <html>
        <head>
          <style>
            .lab-header {{
              background: #2563eb;
              color: #fff;
              padding: 24px 0 12px 0;
              text-align: center;
              font-size: 2rem;
              font-weight: bold;
              letter-spacing: 1px;
            }}
            .code-box {{
              background: #f1f5f9;
              color: #1e293b;
              font-size: 2.5rem;
              font-weight: 700;
              border-radius: 12px;
              padding: 24px 0;
              margin: 32px auto;
              width: 320px;
              text-align: center;
              border: 2px solid #2563eb;
              letter-spacing: 4px;
            }}
            .footer {{
              text-align: center;
              color: #64748b;
              font-size: 1rem;
              margin-top: 32px;
            }}
          </style>
        </head>
        <body>
          <div class="lab-header">Majeed Agricultural Robotics Lab</div>
          <div style="text-align:center;margin-top:32px;">
            <h2>Login Verification Code</h2>
            <div class="code-box">{code}</div>
            <p>Enter this code in the login form to access your account.<br/>This code is valid for one use only.</p>
          </div>
          <div class="footer">If you did not request this code, you can ignore this email.<br/>Majeed Lab Website</div>
        </body>
        </html>
        '''
        send_mail(
            subject,
            text_message,
            'no-reply@majeedlab.org',
            [email],
            fail_silently=False,
            html_message=html_message,
        )
        return Response({'detail': 'Login code sent.'})

class VerifyLoginCodeView(APIView):
    def post(self, request):
        serializer = LoginCodeVerifySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        email = serializer.validated_data['email'].lower()
        code = serializer.validated_data['code']
        User = get_user_model()
        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            return Response({'detail': 'User not found.'}, status=404)
        try:
            login_code = LoginCode.objects.filter(user=user, code=code, is_used=False).latest('created_at')
        except LoginCode.DoesNotExist:
            return Response({'detail': 'Invalid or expired code.'}, status=400)
        login_code.is_used = True
        login_code.save()
        try:
            token, _ = Token.objects.get_or_create(user=user)
        except AttributeError:
            return Response({'detail': 'Token authentication is not configured. Please install and migrate rest_framework.authtoken.'}, status=500)
        return Response({'token': token.key})

class LabImageViewSet(viewsets.ModelViewSet):
    queryset = LabImage.objects.all()
    serializer_class = LabImageSerializer

@csrf_exempt
def upload_image(request):
    if request.method == 'POST' and request.FILES.get('image'):
        file = request.FILES['image']
        LabImage.objects.create(
            name=file.name,
            image_data=file.read(),
            content_type=file.content_type
        )
        return HttpResponse('Image uploaded successfully')
    return HttpResponse('Upload an image via POST')

def serve_image(request, image_id):
    try:
        img = LabImage.objects.get(pk=image_id)
        return HttpResponse(img.image_data, content_type=img.content_type)
    except LabImage.DoesNotExist:
        raise Http404('Image not found')

@api_view(['POST'])
@parser_classes([MultiPartParser, FormParser])
def upload_profile_image(request):
    """
    Upload an image and assign it to a Student or Professor in one step.
    Expects: 'image' (file), 'target_type' ('student' or 'professor'), 'target_id' (int)
    """
    file = request.FILES.get('image')
    target_type = request.data.get('target_type')
    target_id = request.data.get('target_id')
    if not file or not target_type or not target_id:
        return Response({'error': 'Missing required fields.'}, status=400)
    # Create LabImage
    lab_image = LabImage.objects.create(
        name=file.name,
        image_data=file.read(),
        content_type=file.content_type
    )
    # Assign to Student or Professor
    if target_type == 'student':
        try:
            student = Student.objects.get(pk=target_id)
            student.image_lab = lab_image
            student.save()
        except Student.DoesNotExist:
            return Response({'error': 'Student not found.'}, status=404)
    elif target_type == 'professor':
        try:
            professor = Professor.objects.get(pk=target_id)
            professor.image_lab = lab_image
            professor.save()
        except Professor.DoesNotExist:
            return Response({'error': 'Professor not found.'}, status=404)
    else:
        return Response({'error': 'Invalid target_type.'}, status=400)
    return Response({'success': True, 'lab_image_id': lab_image.id})

class LabFileViewSet(viewsets.ModelViewSet):
    queryset = LabFile.objects.all()
    serializer_class = LabFileSerializer

@api_view(['POST'])
@parser_classes([MultiPartParser, FormParser])
def upload_profile_cv(request):
    file = request.FILES.get('cv')
    target_type = request.data.get('target_type')
    target_id = request.data.get('target_id')
    if not file or not target_type or not target_id:
        return Response({'error': 'Missing required fields.'}, status=400)
    lab_file = LabFile.objects.create(
        name=file.name,
        file_data=file.read(),
        content_type=file.content_type
    )
    if target_type == 'student':
        try:
            student = Student.objects.get(pk=target_id)
            student.cv_lab = lab_file
            student.save()
        except Student.DoesNotExist:
            return Response({'error': 'Student not found.'}, status=404)
    else:
        return Response({'error': 'Invalid target_type.'}, status=400)
    return Response({'success': True, 'lab_file_id': lab_file.id})

def serve_file(request, file_id):
    try:
        file = LabFile.objects.get(pk=file_id)
        response = HttpResponse(file.file_data, content_type=file.content_type)
        response['Content-Disposition'] = f'attachment; filename="{file.name}"'
        return response
    except LabFile.DoesNotExist:
        raise Http404('File not found')
