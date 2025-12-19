from graphene_django import DjangoObjectType
from .models import Category, Lesson
import graphene
# read category
class CategoryType(DjangoObjectType):
    class Meta:
        model = Category
        fields = ['id', 'name']

class CategoryQuery(graphene.ObjectType):
    categories = graphene.List(CategoryType)

    def resolve_categories(root, info):
        return Category.objects.all()
# read lesson
class LessonType(DjangoObjectType):
    class Meta:
        model = Lesson
        fields = ['id', 'category', 'title', 'description', 'url']

class LessonQuery(graphene.ObjectType):
    lessons = graphene.List(LessonType)
    def resolve_lessons(root, info):
        return Lesson.objects.all()
    
class Query(CategoryQuery, LessonQuery, graphene.ObjectType):
    pass
    
# create

class CreateCategory(graphene.Mutation):
    class Arguments:
        name = graphene.String(required=True)  
    category = graphene.Field(CategoryType)

    def mutate(root, info, name):
        category = Category(name=name)
        category.save()
        return CreateCategory(category=category)

# create lessons
class CreateLesson(graphene.Mutation):
    class Arguments:
        title = graphene.String(required=True)
        description = graphene.String(required=True)
        url = graphene.String(required=True)
        category_id = graphene.ID(required=True) 
    lesson = graphene.Field(LessonType)

    def mutate(root, info, title, description, url, category_id):
        category = Category.objects.get(id=category_id)
        lesson = Lesson.objects.create(
            title=title,
            description=description,
            url=url,
            category=category
        )
        return CreateLesson(lesson=lesson)


# update
class UpdateCategory(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)
        name = graphene.String(required=True)

    category = graphene.Field(CategoryType)

    def mutate(root, info, id, name):
        category = Category.objects.get(pk=id)
        category.name = name
        category.save()
        return UpdateCategory(category=category)
    
# update lesson
class UpdateLesson(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)
        title = graphene.String(required=True)
        description = graphene.String(required=True)
        url = graphene.String(required=True)
        category_id = graphene.ID(required=True) 

    lesson = graphene.Field(LessonType)

    def mutate(root, info, id, title, description, url, category_id):
        lesson = Lesson.objects.get(pk=id)
        category = Category.objects.get(pk=category_id)
        lesson.title = title
        lesson.description = description
        lesson.url = url
        lesson.category = category
        lesson.save()
        return UpdateLesson(lesson=lesson)


# delete
class DeleteCategory(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)

    success = graphene.Boolean()

    def mutate(root, info, id):
        try:
            category = Category.objects.get(id=id)
            category.delete()
            return DeleteCategory(success=True)
        except Category.DoesNotExist:
            return DeleteCategory(success=False)
# delete lessons
class DeleteLesson(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)
    success = graphene.Boolean()
    def mutate(root, info, id):
        try:
            lesson = Lesson.objects.get(pk=id)
            lesson.delete()
            return DeleteLesson(success=True)
        except Lesson.DoesNotExist:
            return DeleteLesson(success=False)

# mutation
class Mutation(graphene.ObjectType):
    create_category = CreateCategory.Field()
    update_categgory = UpdateCategory.Field()
    delete_category = DeleteCategory.Field()
    createLesson = CreateLesson.Field()
    updateLesson = UpdateLesson.Field()
    deleteLesson = DeleteLesson.Field()

"""
#============================
Gaphql for Lesson model
#============================
"""
