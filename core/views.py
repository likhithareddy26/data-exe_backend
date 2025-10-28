from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from PyPDF2 import PdfReader

@api_view(['GET'])
def home(request):
    return Response({
        "message": "Welcome to Data Extraction Backend API",
        "docs": "/api/v1/extract/"
    })

@api_view(['POST'])
def extract_text(request):
    file = request.FILES.get('file')
    if not file:
        return Response({"error": "No file uploaded"}, status=status.HTTP_400_BAD_REQUEST)

    try:
        reader = PdfReader(file)
        text = ""
        for page in reader.pages:
            text += page.extract_text() or ""
        return Response({
            "filename": file.name,
            "extracted_text": text.strip() if text else "No readable text found"
        })
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
