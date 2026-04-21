from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.mail import send_mail
from django.db.models import Q
from .models import Category, Product
from .forms import CategoryForm, ProductForm
from django.utils import timezone

@login_required
def dashboard(request):
    total_products = Product.objects.count()
    total_categories = Category.objects.count()
    low_stock_products = Product.objects.filter(quantity__lt=5)
    
    context = {
        'total_products': total_products,
        'total_categories': total_categories,
        'low_stock_products': low_stock_products,
        'low_stock_count': low_stock_products.count(),
    }
    return render(request, 'inventory/dashboard.html', context)


@login_required
def category_list(request):
    categories = Category.objects.all().order_by('name')
    return render(request, 'inventory/category_list.html', {'categories': categories})


@login_required
def category_add(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            
            if Category.objects.filter(name__iexact=name).exists():
                messages.error(request, "Category with this name already exists!")
            else:
                Category.objects.create(name=name)
                messages.success(request, f"Category '{name}' added successfully!")
                return redirect('category_list')
    else:
        form = CategoryForm()
    
    return render(request, 'inventory/category_form.html', {
        'form': form,
        'title': 'Add New Category'
    })


@login_required
def category_edit(request, pk):
    category = get_object_or_404(Category, pk=pk)
    
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            
            if Category.objects.filter(name__iexact=name).exclude(pk=pk).exists():
                messages.error(request, "Category with this name already exists!")
            else:
                category.name = name
                category.save()
                messages.success(request, f"Category updated to '{name}' successfully!")
                return redirect('category_list')
    else:
        form = CategoryForm(initial={'name': category.name})
    
    return render(request, 'inventory/category_form.html', {
        'form': form,
        'title': 'Edit Category'
    })


@login_required
def category_delete(request, pk):
    category = get_object_or_404(Category, pk=pk)
    
    if request.method == 'POST':
        category_name = category.name
        category.delete()
        messages.success(request, f"Category '{category_name}' deleted successfully!")
        return redirect('category_list')
    
    return render(request, 'inventory/category_confirm_delete.html', {'category': category})


@login_required
def product_list(request):
    query = request.GET.get('search', '')
    products = Product.objects.all().order_by('-created_at')
    
    if query:
        products = products.filter(name__icontains=query)
    
    context = {
        'products': products,
        'query': query,
    }
    return render(request, 'inventory/product_list.html', context)


@login_required
def product_add(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            quantity = form.cleaned_data['quantity']
            price = form.cleaned_data['price']
            
            category_id = request.POST.get('category')
            try:
                category = Category.objects.get(pk=category_id)
            except Category.DoesNotExist:
                messages.error(request, "Selected category does not exist!")
                return redirect('product_add')
            
            product = Product.objects.create(
                name=name,
                category=category,
                quantity=quantity,
                price=price
            )
            
            if quantity < 5:
                send_mail(
                    subject='Low Stock Alert - New Product Added',
                    message=f"Product '{name}' has been added with low stock.\n"
                            f"Current Quantity: {quantity}\n"
                            f"Category: {category.name}\n"
                            f"Price: ₹{price}",
                    from_email='inventory@yourproject.com',
                    recipient_list=['admin@yourproject.com'],
                    fail_silently=True,
                )
                messages.info(request, "Low stock email alert sent (check console)!")
            
            messages.success(request, f"Product '{name}' added successfully!")
            return redirect('product_list')
    else:
        form = ProductForm()
    
    categories = Category.objects.all().order_by('name')
    return render(request, 'inventory/product_form.html', {
        'form': form,
        'categories': categories,
        'title': 'Add New Product'
    })


@login_required
def product_edit(request, pk):
    product = get_object_or_404(Product, pk=pk)
    
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            quantity = form.cleaned_data['quantity']
            price = form.cleaned_data['price']
            
            category_id = request.POST.get('category')
            try:
                category = Category.objects.get(pk=category_id)
            except Category.DoesNotExist:
                messages.error(request, "Selected category does not exist!")
                return redirect('product_edit', pk=pk)
            
            product.name = name
            product.category = category
            product.quantity = quantity
            product.price = price
            product.save()
            
            messages.success(request, f"Product '{name}' updated successfully!")
            return redirect('product_list')
    else:
        initial_data = {
            'name': product.name,
            'quantity': product.quantity,
            'price': product.price,
        }
        form = ProductForm(initial=initial_data)
    
    categories = Category.objects.all().order_by('name')
    return render(request, 'inventory/product_form.html', {
        'form': form,
        'categories': categories,
        'product': product,  
        'title': 'Edit Product'
    })


@login_required
def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)
    
    if request.method == 'POST':
        product_name = product.name
        product.delete()
        messages.success(request, f"Product '{product_name}' deleted successfully!")
        return redirect('product_list')
    
    return render(request, 'inventory/product_confirm_delete.html', {'product': product})
