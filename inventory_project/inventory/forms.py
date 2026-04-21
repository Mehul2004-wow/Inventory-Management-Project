from django import forms

class CategoryForm(forms.Form):
    name = forms.CharField(max_length=100,label="Category Name",widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter category name'}))


class ProductForm(forms.Form):
    name = forms.CharField(max_length=200,label="Product Name",
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter product name'})
    )
    category = forms.ChoiceField(label="Category",widget=forms.Select(attrs={'class': 'form-control'}))
    quantity = forms.IntegerField(label="Quantity",min_value=0,widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Enter quantity'}))
    price = forms.DecimalField(max_digits=10,decimal_places=2,label="Price (₹)",min_value=0,
        widget=forms.NumberInput(attrs={
            'class': 'form-control', 
            'placeholder': 'Enter price',
            'step': '0.01'
        })
    )