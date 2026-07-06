from django.shortcuts import render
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