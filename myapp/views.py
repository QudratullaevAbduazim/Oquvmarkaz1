from django.shortcuts import render, redirect
from .models import Category, LearningCenter
from django.contrib import messages

def categories_page(request):
    categories = Category.objects.all()
    return render(request, 'categories.html', {'categories': categories})

def centers_by_category(request, pk):
    category = Category.objects.filter(pk=pk).first()
    centers = category.centers.all()
    return render(request, 'centers_by_category.html', {'category': category, 'centers': centers})

def center_detail(request, pk):
    center = LearningCenter.objects.filter(pk=pk).first()
    return render(request, 'center_detail.html', {'center': center})

def create_center(request):
    categories = Category.objects.all()
    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')
        address = request.POST.get('address')
        phone = request.POST.get('phone')
        category_id = request.POST.get('category')
        image = request.FILES.get('image')

        category = Category.objects.filter(id=category_id).first()
        if not category:
            messages.error(request, "Kategoriya topilmadi!")
        else:
            LearningCenter.objects.create(
                name=name,
                description=description,
                address=address,
                phone=phone,
                category=category,
                image=image
            )
            messages.success(request, "O‘quv markaz yaratildi!")
            return redirect('categories_page')

    return render(request, 'create_center.html', {'categories': categories})

def update_center(request, pk):
    center = LearningCenter.objects.filter(pk=pk).first()
    if not center:
        messages.error(request, "O‘quv markaz topilmadi!")
        return redirect('categories_page')

    categories = Category.objects.all()

    if request.method == 'POST':
        center.name = request.POST.get('name')
        center.description = request.POST.get('description')
        center.address = request.POST.get('address')
        center.phone = request.POST.get('phone')
        category_id = request.POST.get('category')
        category = Category.objects.filter(id=category_id).first()
        if category:
            center.category = category
        if request.FILES.get('image'):
            center.image = request.FILES.get('image')
        center.save()
        messages.success(request, "O‘quv markaz yangilandi!")
        return redirect('center_detail', pk=center.pk)

    return render(request, 'update_center.html', {'center': center, 'categories': categories})

def delete_center(request, pk):
    center = LearningCenter.objects.filter(pk=pk).first()
    if not center:
        messages.error(request, "O‘quv markaz topilmadi!")
        return redirect('categories_page')

    if request.method == 'POST':
        center.delete()
        messages.success(request, "O‘quv markaz o‘chirildi!")
        return redirect('categories_page')

    return render(request, 'delete_center.html', {'center': center})
