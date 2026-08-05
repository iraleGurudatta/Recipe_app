from django.shortcuts import render, redirect
from .models import Recipe

# # Create your views here.
# def recipe(request):
#     if request.method == 'POST':
#         data = request.POST
#         recipe_name = data.get('recipe_name')
#         recipe_description = data.get('recipe_description')
#         recipe_image = request.FILES.get('recipe_image')
#         print(recipe_name, recipe_description, recipe_image)
#         Recipe.objects.create(
#             recipe_name=recipe_name,
#             recipe_description=recipe_description,
#             recipe_image=recipe_image
#         )
#     return render(request, 'recipe.html')
def recipe(request):
    if request.method == "POST":
        print(request.POST)
        print(request.FILES)

        recipe_name = request.POST.get("recipe_name")
        recipe_description = request.POST.get("recipe_description")
        recipe_image = request.FILES.get("recipe_image")

        print(recipe_name)
        print(recipe_description)
        print(recipe_image)

        Recipe.objects.create(
            recipe_name=recipe_name,
            recipe_description=recipe_description,
            recipe_image=recipe_image
        )
    queryset = Recipe.objects.all()
    context = {
        "recipes": queryset
    }
    

    return render(request, "recipe.html", context)
def update_recipe(request, recipe_id):
    queryset = Recipe.objects.get(id=recipe_id)
    if request.method == "POST":
        data = request.POST
        recipe_name = data.get('recipe_name')
        recipe_description = data.get('recipe_description')
        recipe_image = request.FILES.get('recipe_image')

        queryset.recipe_name = recipe_name
        queryset.recipe_description = recipe_description
        if recipe_image:
            queryset.recipe_image = recipe_image
        queryset.save()
    
    context = {
        "recipe": queryset
    }
    return render(request, "update_recipe.html", context)
def delete_recipe(request, recipe_id):
    queryset = Recipe.objects.get(id=recipe_id)
    if request.method == "POST":
        queryset.delete()
    
    return redirect("recipe")
def login_page(request):
    return render(request, "login.html")