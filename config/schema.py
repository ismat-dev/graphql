import graphene
from app.schema import Query
from app.schema import Mutation

schema = graphene.Schema(query=Query, mutation=Mutation)
