from django import forms

class CropSelectionForm(forms.Form):
    CROP_CHOICES = [
        ("Maize", "Maize"),
        ("Beans", "Beans"),
        ("Tomatoes", "Tomatoes"),
        ("Rice", "Rice"),
    ]
    crop_name = forms.ChoiceField(label="Select Crop", choices=CROP_CHOICES)

