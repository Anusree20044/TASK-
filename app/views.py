from django.shortcuts import render

# Create your views here.

from .models import Task,User

from .serializers import TaskSerializer,UserSerializer

from rest_framework.views import APIView

from rest_framework.response import Response

class TaskListCreateView(APIView):
    
    def get(self,request):

        tasks = Task.objects.all()

        serializer = TaskSerializer(tasks,many=True)

        return Response(serializer.data)

    def post(self,request):

        serializer = TaskSerializer(data=request.data)

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data,status=201)

        return Response(serializer.errors,status=400)

class TaskRetriveUpdateDestroyView(APIView):

    def get(self,request,*args,**kwargs):

        task = Task.objects.get(id=id)

        serializer = TaskSerializer

        return Response(serializer.data)

    def put(self,request,*args,**kwargs):

        task = Task.objects.get(id=id)

        serializer = TaskSerializer(task,data=request.data)

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data)

        return Response(serializer.errors,status=400)

    def patch(self,request,*args,**kwargs):

        task = Task.objects.get(id=id)

        serializer = TaskSerializer(instance=task,data=request.data,partial=True)

        if serializer.is_valid():
        
            serializer.save()
        
            return Response(serializer.data)
        
        return Response(serializer.errors,status=400)

    def delete(self,request,*args,**kwags):

        serializer = TaskSerializer

        task = Task.objects.get(id=id)

        task.delete()

        data = {'msg':'deleted'}
        
        return Response(data,status=200)




        

        