from django import forms
from .models import Inquiry

class InquiryForm(forms.Form):
    name = forms.CharField(label="姓名", max_length=50)
    email = forms.EmailField(label="Email")
    message = forms.CharField(label="留言內容", widget=forms.Textarea)

class InquiryForm(forms.ModelForm):
    class Meta:
        model = Inquiry
        fields = ['name', 'email', 'message']