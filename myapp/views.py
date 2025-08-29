from django.shortcuts import render

# Create your views here.
from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def market(request):
    return render(request, 'market.html')

def fertilizer(request):
    return render(request, 'fertilizer.html')

def pesticides(request):
    return render(request, 'pesticides.html')

def weather(request):
    return render(request, 'weather.html')

def finance(request):
    return render(request, 'finance.html')

def equipment(request):
    return render(request, 'equipment.html')

def soil(request):
    return render(request, 'soil.html')

from django.shortcuts import render
from .forms import CropSelectionForm

from django.shortcuts import render
from .forms import CropSelectionForm

def crops(request):
    # Example crop database (you can expand this later)
    crop_data = {
        "Maize": {
            "date_planted": "2025-08-01",
            "needs": ["Nitrogen fertilizer", "Adequate water", "Sunlight"],
            "advice": ["Weed weekly", "Check soil moisture", "Spray pesticides if pests appear"],
            "completed_processes": [
                {"date": "2025-08-20", "process": "Weeding"},
                {"date": "2025-08-15", "process": "Fertilization"},
            ],
        },
        "Beans": {
            "date_planted": "2025-07-25",
            "needs": ["Phosphorus fertilizer", "Medium water", "Warm temperatures"],
            "advice": ["Add mulch to retain moisture", "Monitor for aphids"],
            "completed_processes": [
                {"date": "2025-08-10", "process": "Soil Tilling"},
                {"date": "2025-08-05", "process": "Watering"},
            ],
        },
        "Tomatoes": {
            "date_planted": "2025-07-10",
            "needs": ["Potassium fertilizer", "Regular watering", "Warm weather"],
            "advice": ["Stake plants to support growth", "Prune side shoots", "Spray fungicides if needed"],
            "completed_processes": [
                {"date": "2025-08-12", "process": "Pruning"},
                {"date": "2025-08-02", "process": "Fertilization"},
            ],
        },
        "Rice": {
            "date_planted": "2025-06-15",
            "needs": ["Flooded water", "Nitrogen fertilizer", "Warm climate"],
            "advice": ["Maintain water levels", "Control weeds early"],
            "completed_processes": [
                {"date": "2025-07-20", "process": "Water Management"},
                {"date": "2025-07-05", "process": "Fertilization"},
            ],
        },
    }

    selected_crop = None
    form = CropSelectionForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        crop_name = form.cleaned_data["crop_name"]
        selected_crop = crop_data.get(crop_name)

    context = {
        "form": form,
        "selected_crop": selected_crop,
    }
    return render(request, 'crops.html', context)
