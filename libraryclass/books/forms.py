from django import  forms
# class AddbooksForm(forms.Form):
#     title=forms.CharField()
#     author=forms.CharField()
#     price=forms.IntegerField()
#     pages=forms.IntegerField()
#     language=forms.CharField()

from books.models import Books
class AddbooksForm(forms.ModelForm):
    class Meta:
        model=Books
        fields='__all__'